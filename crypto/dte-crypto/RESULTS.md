# DTE (crypto): results

Script: `DTE_Crypto.pine` (TradingView: **DTE_Crypto**). Rules and pass/fail were fixed in `README.md` before the run. TradingView Deep Backtesting on Binance perps, 5m, entire history (Nov 2019 – Dec 2026). Costs: 0.05% per side plus 2-tick slippage; $500 risk; R = net P&L / $500. Raw exports are in `rounds/`; analysis is `analyze_dte.py`.

## R0: full DTE rule set (December 10, 2026)

All of D + T + E are required: delivery from a frozen 15m/1h/4h FVG, no opposing 1h/4h containment, ≥3 untapped pivots toward the target, a protected stop with a sweep, and a V-shape 5m inversion. Entries close 09:35–11:00 ET, weekdays, one trade per day, 1R target, breakeven at first structure.

| Run | Trades | Win rate | Expectancy | PF | Net | 2019–2023 | 2024–2026 |
|---|---|---|---|---|---|---|---|
| R0a ETH, tight stop | 70 | 44.3% | −0.148R | 0.70 | −10.4R | −0.25R (31) | −0.07R (39) |
| R0a BTC, tight stop | 68 | 54.4% | −0.082R | 0.83 | −5.6R | +0.08R (24) | −0.17R (44) |
| R0b ETH, swing stop | 131 | 46.6% | −0.066R | 0.83 | −8.6R | −0.12R (58) | −0.02R (73) |
| R0b BTC, swing stop | 148 | 46.6% | −0.073R | 0.82 | −10.8R | −0.22R (57) | +0.02R (91) |

**Verdict: FAIL.** The swing-stop runs (n ≥ 100) are negative on both symbols. The tight-stop runs have fewer than 100 trades, so they aren't formally judged, but both are negative.

### Costs vs. edge

| Run | Median stop | Fees per trade | Expectancy before fees | After fees |
|---|---|---|---|---|
| R0a ETH | 0.61% | 0.18R | +0.03R | −0.15R |
| R0a BTC | 0.52% | 0.24R | +0.16R | −0.08R |
| R0b ETH | 0.93% | 0.11R | +0.05R | −0.07R |
| R0b BTC | 0.75% | 0.15R | +0.08R | −0.07R |

Fees per trade cover the round trip only, excluding slippage.

This is the first version of any instructor model here that is positive **before** fees. The gross edge is +0.03 to +0.16R, but with 70–150 trades the standard error is about ±0.08–0.12R, so it can't be told apart from zero. Taker fees on 0.5–0.9% stops are larger than any edge measured.

### SMT tag (BTC ↔ ETH divergence)

The tag was recorded, not filtered on. The results are inconsistent:
- ETH tight stop: +0.26R on 13 trades.
- BTC tight stop: −0.22R on 10 trades.
- BTC swing stop: −0.35R on 22 trades.

The samples are too small to support a rule.

### Exploratory: larger targets

These come from 10R feature runs, re-simulated from each trade's max favorable excursion, with time exits at 12:00 ET.

| Target | ETH tight IS / OOS | BTC tight IS / OOS | ETH swing IS / OOS | BTC swing IS / OOS |
|---|---|---|---|---|
| 1R | −0.30 / −0.11 | −0.02 / −0.21 | −0.19 / −0.04 | −0.25 / 0.00 |
| 1.5R | −0.27 / −0.06 | +0.02 / −0.10 | −0.24 / +0.06 | −0.19 / +0.02 |
| 2R | −0.23 / −0.01 | −0.04 / −0.07 | −0.24 / +0.06 | −0.18 / 0.00 |
| 3R | −0.43 / +0.04 | +0.04 / −0.09 | −0.26 / +0.08 | −0.10 / +0.04 |

IS = 2019–2023 and OOS = 2024–2026, in R per trade after costs.

No target is positive in 2019–2023 on both symbols, so nothing qualifies to carry forward. The small positives in 2024–2026 on the swing-stop runs come with a negative 2019–2023 and can't be selected without fitting to the hold-out.

## Overall

Tested so far:
- NQ execution: `../../reconstruction/08-NQ-EXECUTION-ROUNDS.md`
- Monday range ×2: `../monday-range/RESULTS.md`
- DTE crypto (this file)

All are negative after costs; the best is roughly break-even before fees. The instructor's mechanical rules, as written in his videos, don't produce a measurable edge on NQ, BTC or ETH.
