#!/usr/bin/env python3
"""
BTC 金字塔策略回测脚本
基于 Paul Wei 的区间金字塔策略逻辑，结合 OKX 历史数据。

策略核心：
1. 在预设价格区间内分批挂单（不追涨杀跌）
2. 上涨到止盈区：分批平仓 70%
3. 下跌到加仓区：预留资金分批加仓
4. 底仓低杠杆（3x），清算价设得极远

使用方式：
    python3 btc_pyramid_backtest.py [--data BTC-USDT-1d.csv] [--start 2020-01-01] [--end 2026-04-18]

参数说明：
    --data: OHLCV CSV 文件路径（需含 timestamp,open,high,low,close,volume 列）
    --start: 回测起始日期
    --end: 回测结束日期
    --initial-capital: 初始资金（USD），默认 10000
    --pyramid-levels: 金字塔层数，默认 5
    --tp-ratio: 止盈比例，默认 0.7
"""

import argparse
import csv
import sys
from datetime import datetime
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Order:
    """挂单"""
    price: float
    side: str  # 'buy' or 'sell'
    quantity: float
    filled: bool = False
    fill_date: Optional[str] = None


@dataclass
class Position:
    """持仓"""
    entry_price: float = 0.0
    quantity: float = 0.0
    avg_price: float = 0.0
    total_cost: float = 0.0


@dataclass
class PyramidConfig:
    """金字塔策略配置"""
    initial_capital: float = 10000.0
    leverage: float = 3.0
    base_position_pct: float = 0.3  # 底仓占总资金比例
    tp_ratio: float = 0.7  # 止盈平仓比例
    pyramid_levels: int = 5  # 金字塔层数
    take_profit_pct: float = 0.05  # 止盈区间（距均价上涨 5% 开始分批止盈）
    add_position_pct: float = 0.15  # 加仓区间（距均价下跌 15% 开始分批加仓）
    liquidation_distance_pct: float = 0.66  # 清算距离（距均价 66%）


@dataclass
class BacktestResult:
    """回测结果"""
    total_return_pct: float = 0.0
    max_drawdown_pct: float = 0.0
    sharpe_ratio: float = 0.0
    win_rate: float = 0.0
    total_trades: int = 0
    avg_profit_per_trade: float = 0.0
    final_capital: float = 0.0
    equity_curve: List[dict] = field(default_factory=list)
    trade_log: List[dict] = field(default_factory=list)


def load_csv(filepath: str) -> List[dict]:
    """加载 OHLCV CSV 数据"""
    data = []
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append({
                'timestamp': row.get('timestamp', row.get('date', row.get('time', ''))),
                'open': float(row.get('open', 0)),
                'high': float(row.get('high', 0)),
                'low': float(row.get('low', 0)),
                'close': float(row.get('close', 0)),
                'volume': float(row.get('volume', row.get('vol', 0))),
            })
    return data


def calculate_indicators(data: List[dict], ema_fast: int = 50, ema_slow: int = 200) -> List[dict]:
    """计算 EMA 和市场状态"""
    for row in data:
        row['ema_fast'] = None
        row['ema_slow'] = None
        row['regime'] = 'unknown'
    
    # EMA 计算
    ema_f = None
    ema_s = None
    mult_f = 2 / (ema_fast + 1)
    mult_s = 2 / (ema_slow + 1)
    
    for i, row in enumerate(data):
        close = row['close']
        if i == 0:
            ema_f = close
            ema_s = close
        else:
            ema_f = close * mult_f + ema_f * (1 - mult_f)
            ema_s = close * mult_s + ema_s * (1 - mult_s)
        
        row['ema_fast'] = ema_f
        row['ema_slow'] = ema_s
        row['regime'] = 'bull' if ema_f > ema_s else 'bear'
    
    return data


def run_backtest(data: List[dict], config: PyramidConfig) -> BacktestResult:
    """执行金字塔策略回测"""
    result = BacktestResult()
    
    capital = config.initial_capital
    cash = capital * (1 - config.base_position_pct)  # 预留资金
    position = Position()
    pending_orders: List[Order] = []
    
    # 状态标记
    in_position = False
    entry_bar = 0
    
    for i, bar in enumerate(data):
        date = bar.get('timestamp', f'day_{i}')
        price = bar['close']
        regime = bar.get('regime', 'bear')
        
        # ========== 开仓逻辑 ==========
        if not in_position:
            # 熊市转牛市时开仓
            if i > 0 and data[i-1].get('regime') == 'bear' and regime == 'bull':
                position_size = capital * config.base_position_pct * config.leverage
                qty = position_size / price
                position.entry_price = price
                position.quantity = qty
                position.avg_price = price
                position.total_cost = position_size
                cash -= position_size / config.leverage
                
                # 生成金字塔挂单
                for level in range(1, config.pyramid_levels + 1):
                    add_pct = config.add_position_pct * (level / config.pyramid_levels)
                    add_price = price * (1 - add_pct)
                    add_qty = (capital * config.base_position_pct * config.leverage / config.pyramid_levels) / add_price
                    pending_orders.append(Order(price=add_price, side='buy', quantity=add_qty))
                
                # 生成止盈挂单
                for level in range(1, config.pyramid_levels + 1):
                    tp_pct = config.take_profit_pct * (level / config.pyramid_levels)
                    tp_price = price * (1 + tp_pct)
                    tp_qty = position.quantity * config.tp_ratio / config.pyramid_levels
                    pending_orders.append(Order(price=tp_price, side='sell', quantity=tp_qty))
                
                in_position = True
                entry_bar = i
                result.trade_log.append({
                    'date': date, 'action': 'OPEN', 'price': price,
                    'qty': qty, 'reason': f'EMA crossover ({regime})'
                })
        
        # ========== 持仓管理逻辑 ==========
        elif in_position:
            # 检查挂单触发
            for order in pending_orders:
                if not order.filled:
                    if order.side == 'buy' and bar['low'] <= order.price:
                        # 加仓
                        cost = order.quantity * order.price
                        new_total_cost = position.total_cost + cost
                        new_total_qty = position.quantity + order.quantity
                        position.avg_price = new_total_cost / new_total_qty
                        position.quantity = new_total_qty
                        position.total_cost = new_total_cost
                        cash -= cost / config.leverage
                        order.filled = True
                        order.fill_date = date
                        result.trade_log.append({
                            'date': date, 'action': 'ADD', 'price': order.price,
                            'qty': order.quantity, 'avg_price': position.avg_price
                        })
                    
                    elif order.side == 'sell' and bar['high'] >= order.price:
                        # 止盈
                        revenue = order.quantity * order.price
                        cash += revenue / config.leverage
                        position.quantity -= order.quantity
                        order.filled = True
                        order.fill_date = date
                        result.trade_log.append({
                            'date': date, 'action': 'TP', 'price': order.price,
                            'qty': order.quantity, 'remaining': position.quantity
                        })
            
            # 清算检查
            liquidation_price = position.avg_price * (1 - config.liquidation_distance_pct)
            if bar['low'] <= liquidation_price:
                # 被清算
                cash += 0  # 清算后剩余约 0
                position = Position()
                pending_orders.clear()
                in_position = False
                result.trade_log.append({
                    'date': date, 'action': 'LIQUIDATED', 'price': bar['low'],
                    'liquidation_price': liquidation_price
                })
            
            # 牛市转熊市 + 全部止盈完成 → 全部平仓
            elif i > entry_bar + 1 and regime == 'bear' and all(o.filled or o.side == 'buy' for o in pending_orders):
                if position.quantity > 0:
                    revenue = position.quantity * price
                    cash += revenue / config.leverage
                    result.trade_log.append({
                        'date': date, 'action': 'CLOSE', 'price': price,
                        'qty': position.quantity, 'reason': 'Regime change + all TP done'
                    })
                    result.total_trades += 1
                position = Position()
                pending_orders.clear()
                in_position = False
        
        # 计算权益
        unrealized = position.quantity * (price - position.avg_price) if in_position else 0
        equity = cash + position.quantity * price / config.leverage if in_position else cash
        
        result.equity_curve.append({
            'date': date,
            'price': price,
            'equity': equity,
            'position_qty': position.quantity,
            'avg_price': position.avg_price,
            'regime': regime
        })
    
    # 计算指标
    result.final_capital = result.equity_curve[-1]['equity'] if result.equity_curve else config.initial_capital
    result.total_return_pct = (result.final_capital - config.initial_capital) / config.initial_capital * 100
    
    # 最大回撤
    peak = config.initial_capital
    max_dd = 0
    for point in result.equity_curve:
        if point['equity'] > peak:
            peak = point['equity']
        dd = (peak - point['equity']) / peak
        if dd > max_dd:
            max_dd = dd
    result.max_drawdown_pct = max_dd * 100
    
    # 胜率
    profitable_trades = sum(1 for t in result.trade_log if t['action'] == 'CLOSE')
    result.win_rate = profitable_trades / max(result.total_trades, 1) * 100
    
    return result


def print_report(result: BacktestResult, config: PyramidConfig):
    """打印回测报告"""
    print("\n" + "=" * 60)
    print("  BTC 金字塔策略回测报告")
    print("  Strategy: Paul Wei-style Pyramid")
    print("=" * 60)
    print(f"  初始资金:     ${config.initial_capital:,.2f}")
    print(f"  最终资金:     ${result.final_capital:,.2f}")
    print(f"  总收益率:     {result.total_return_pct:+.2f}%")
    print(f"  最大回撤:     {result.max_drawdown_pct:.2f}%")
    print(f"  交易次数:     {result.total_trades}")
    print(f"  胜率:         {result.win_rate:.1f}%")
    print(f"  回测天数:     {len(result.equity_curve)}")
    print("=" * 60)
    
    if result.trade_log:
        print(f"\n  最近交易记录（最近 10 条）:")
        for trade in result.trade_log[-10:]:
            action = trade['action']
            price = trade.get('price', 0)
            qty = trade.get('qty', 0)
            extra = ""
            if 'avg_price' in trade:
                extra = f" | 均价: ${trade['avg_price']:,.2f}"
            if 'remaining' in trade:
                extra = f" | 剩余: {trade['remaining']:.6f}"
            print(f"    {trade['date']} | {action:12s} | ${price:,.2f} | qty={qty:.6f}{extra}")


def main():
    parser = argparse.ArgumentParser(description='BTC 金字塔策略回测')
    parser.add_argument('--data', type=str, help='OHLCV CSV 文件路径')
    parser.add_argument('--start', type=str, default='2020-01-01', help='回测起始日期')
    parser.add_argument('--end', type=str, default=None, help='回测结束日期')
    parser.add_argument('--initial-capital', type=float, default=10000, help='初始资金（USD）')
    parser.add_argument('--pyramid-levels', type=int, default=5, help='金字塔层数')
    parser.add_argument('--tp-ratio', type=float, default=0.7, help='止盈比例')
    
    args = parser.parse_args()
    
    config = PyramidConfig(
        initial_capital=args.initial_capital,
        pyramid_levels=args.pyramid_levels,
        tp_ratio=args.tp_ratio,
    )
    
    if args.data:
        data = load_csv(args.data)
    else:
        print("⚠️ 未提供数据文件。使用示例数据（仅供演示）。")
        print("   获取真实数据: https://github.com/bwjoke/BTC-Trading-Since-2020")
        print("   或使用 OKX API 获取 BTC-USDT K线数据。")
        # 生成模拟数据用于演示
        data = []
        price = 10000
        import random
        random.seed(42)
        for d in range(365 * 3):
            date = f"2020-{(d // 30) + 1:02d}-{(d % 30) + 1:02d}"
            change = random.gauss(0.001, 0.03)
            price *= (1 + change)
            data.append({
                'timestamp': date,
                'open': price * 0.998,
                'high': price * 1.02,
                'low': price * 0.98,
                'close': price,
                'volume': random.uniform(1000, 50000)
            })
    
    # 计算指标
    data = calculate_indicators(data)
    
    # 运行回测
    result = run_backtest(data, config)
    
    # 输出报告
    print_report(result, config)
    
    print(f"\n💡 Paul Wei 策略要点:")
    print(f"   1. 震荡市思维 > 趋势市思维")
    print(f"   2. 提前挂单，不追涨杀跌")
    print(f"   3. 底仓低杠杆（3x），清算价设得极远")
    print(f"   4. 到达止盈区平仓 {config.tp_ratio*100:.0f}%，保留 {100-config.tp_ratio*100:.0f}% 博弈更高")
    print(f"   5. 下跌到加仓区分批加仓，拉低均价")


if __name__ == '__main__':
    main()
