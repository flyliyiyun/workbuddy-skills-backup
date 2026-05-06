---
name: startup-fundraising
description: |
  Startup fundraising assistant — covers the full lifecycle from pre-seed to exit.
  Use when the user needs help with: fundraising strategy, pitch deck creation or review,
  valuation negotiation, investor outreach, term sheet analysis, equity/option planning,
  cap table management, SAFE vs convertible notes, seed/A/B round preparation,
  due diligence checklist, exit strategy (IPO/M&A/SPAC/direct listing), angel vs VC selection,
  investor directories, demo day preparation, or any startup capital-related question.
  触发词：融资、pitch deck、路演、估值、投资人、种子轮、天使轮、A轮、期权、股权稀释、
  cap table、term sheet、SAFE、可转债、退出策略、IPO、并购、尽职调查、投资人匹配、融资计划。
---

# Startup Fundraising Skill

A comprehensive fundraising assistant for startup founders, covering pre-seed through exit.

## Core Principles

1. **Fundraising is a skill, not a gift** — There are clear playbooks (YC, Sam Altman, Lenny Rachitsky). Learn them.
2. **The single best fundraising hack: build a great company** — All optimization tricks combined account for at most 5% of fundraising success (Sam Altman).
3. **Fundraise fast, then get back to building** — Treat fundraising as a necessary evil, minimize time spent on it.
4. **Clean terms > highest valuation** — Complex terms compound badly in future rounds. Always prefer clarity.

## Workflow Modes

When the user's request involves fundraising, identify the most appropriate workflow and follow it:

### Mode A: Fundraising Strategy Planning

Trigger: "How should I fundraise?", "融资策略", "准备融资", "fundraising plan", "raise seed round"

Steps:
1. Read `references/fundraising-playbook.md` for the full fundraising framework
2. Assess the startup's current stage (pre-seed / seed / Series A / growth)
3. Determine fundraising amount using the YC formula: `engineers × $15k/month × months of runway` (target 12-18 months)
4. Recommend funding instruments (SAFE / convertible note / equity) based on stage
5. Define target dilution range (15-20% normal, avoid >25%)
6. Output a structured fundraising plan with timeline, target amount, instrument, and investor targeting strategy

### Mode B: Pitch Deck Creation or Review

Trigger: "Help me create a pitch deck", "评审路演PPT", "review my deck", "pitch deck template", "做路演"

Steps:
1. Read `references/pitch-deck-guide.md` for the 12-slide framework and 30 legendary deck analyses
2. For **creation**: generate a deck outline following the standard 12-slide structure, customize based on the startup's industry and stage
3. For **review**: evaluate the existing deck against the 7 golden rules from `references/pitch-deck-guide.md`
4. Apply specific lessons from legendary decks (Facebook's data-first approach, Airbnb's 5-year-old test, TikTok's flywheel visualization, etc.)
5. Output actionable feedback with specific slide-by-slide recommendations

### Mode C: Valuation Negotiation

Trigger: "How to negotiate valuation", "估值怎么谈", "投资人问估值怎么回答", "term sheet", "谈判技巧"

Steps:
1. Read `references/fundraising-playbook.md` section on valuation
2. Apply Mark Suster's 7-step response framework — **never name a specific price directly**
3. Use the "anchor but don't lock" strategy: give price signals, not numbers
4. Use the reverse-intelligence-gathering questions to extract market data from VCs
5. Help the user prepare talking points for their specific situation (prior round, traction, etc.)
6. Output a customized negotiation script

### Mode D: Equity & Option Planning

Trigger: "How to allocate options", "期权怎么分", "equity split", "cap table", "ESOP", "股权分配"

Steps:
1. Read `references/fundraising-playbook.md` section on option grants
2. Apply Index Ventures benchmarks for the relevant stage and region
3. Calculate ESOP pool size (10% standard, 20% if needing to attract senior hires or for deep-tech)
4. Generate a role-based option allocation table using the benchmark data
5. Advise on vesting structure (4-year + 1-year cliff, consider back-loaded vesting)
6. Output a complete equity plan recommendation

### Mode E: Exit Strategy

Trigger: "Exit strategy", "退出策略", "IPO", "并购", "上市", "sell company", "M&A"

Steps:
1. Read `references/exit-strategy.md` for the comprehensive exit options analysis
2. Assess market conditions (hot vs cold) and company maturity
3. Compare all 5 exit paths: Traditional IPO, SPAC, Direct Listing, M&A, Secondary Sales
4. Evaluate pros/cons specific to the company's situation
5. Output a tailored exit strategy recommendation with timeline considerations

### Mode F: Investor Matching

Trigger: "Find investors", "匹配投资人", "投资人推荐", "angel investors", "VC list", "找投资人"

Steps:
1. Read `references/investor-directories.md` for the curated investor platform list
2. Understand the startup's stage, industry, geography, and round size
3. Match against appropriate investor types (angels vs VCs, stage-specific)
4. Recommend specific platforms and outreach strategies
5. Advise on warm introduction vs cold outreach approach

## Quick Reference: Key Frameworks

### YC Fundraising Formula
```
Amount needed = Engineers × $15,000/month × Months of runway
Target runway: 12-18 months
Target dilution: 15-20%
```

### 12-Slide Pitch Deck Structure
1. Logo/Tagline → 2. Vision → 3. Problem → 4. Customer → 5. Solution →
6. Market Size (TAM > $1B) → 7. Competition → 8. Traction → 9. Business Model →
10. Team → 11. Summary (3-5 key points) → 12. The Ask

### Valuation Response Framework (Mark Suster)
1. State history → 2. Emphasize progress → 3. State round size →
4. Show market awareness → 5. Let market price → 6. Signal priorities →
7. Reverse-question the VC

### Seed-Stage Option Benchmarks (US, Index Ventures)
| Role | Senior | Mid | Junior |
|------|--------|-----|--------|
| Engineering | 1.00% | 0.45% | 0.15% |
| Product & Design | 1.00% | 0.45% | 0.05% |
| BizDev | 0.35% | 0.10% | 0.05% |
| Community & Marketing | 0.90% | 0.25% | 0.05% |

## References

- `references/fundraising-playbook.md` — Full fundraising framework: timing, process, valuation, instruments, option grants, common mistakes, investor types
- `references/pitch-deck-guide.md` — 12-slide framework + analysis of 30 legendary pitch decks with actionable patterns
- `references/exit-strategy.md` — 5 exit paths compared: IPO, SPAC, Direct Listing, M&A, Secondary Sales
- `references/investor-directories.md` — Curated list of angel/VC platforms, demo days, and outreach strategies

## Data Sources

All knowledge in this skill is derived from publicly available, curated resources:
- Y Combinator Startup Library
- Sam Altman's Startup Playbook
- Mark Suster (Both Sides of the Table)
- Index Ventures (Rewarding Talent)
- a16z (Andreessen Horowitz)
- Lenny Rachitsky's Newsletter
- 37 Legendary Pitch Decks (Piktochart)
- And other sources documented in `references/`
