# Monday Range (crypto): results

Script: `MR_Crypto.pine` (TradingView: **MR_Crypto**). Rules and pass/fail criteria were fixed in `README.md` before any run. TradingView Deep Backtesting, entire history of the Binance perpetuals, 0.05% per side plus 2-tick slippage, $500 risk per trade. R = net P&L / $500. Raw exports are in `rounds/`; analysis is `analyze_mr.py`.

## R0: the instructor's rules as stated (December 10, 2026)

| Symbol / TF | Period | Trades | Win rate | Profit factor | Net | Max DD |
|---|---|---|---|---|---|---|
| BTC 1h | Sep 2019 – Dec 2026 | 272 | 14.3% | 0.71 | −60.0R | 67.7R |
| ETH 1h | Dec 2019 – Dec 2026 | 277 | 15.9% | 0.88 | −26.0R | 35.9R |
| BTC 15m | Sep 2019 – Dec 2026 | 274 | 12.4% | 0.87 | −32.4R | 50.2R |
| ETH 15m | Dec 2019 – Dec 2026 | 277 | 13.0% | 0.88 | −31.5R | 58.0R |

**Verdict: FAIL.** Expectancy is negative on both symbols and both timeframes. Only 2022 and 2025 were positive years, and no symbol/timeframe was positive in a majority of years.

Why the base rules lose:
- The target (opposite Monday extreme) is a median 4.4R away; the stop sits just past the sweep (median 0.9% of price).
- About 12–16% of trades reach the target. Most are stopped out before the midpoint breakeven triggers.
- Costs are about 0.1R per trade because the stops are tight.

## Target variants (instructor's "TP1 internal"), simulated from each trade's max favorable excursion

Targets were chosen on 2019–2023 and checked on 2024–2026.

| Target | BTC 1h IS / OOS | ETH 1h IS / OOS | BTC 15m IS / OOS | ETH 15m IS / OOS |
|---|---|---|---|---|
| 1R | −0.12 / −0.13 | −0.13 / −0.08 | −0.32 / −0.29 | −0.11 / −0.28 |
| 1.5R | −0.06 / −0.17 | −0.11 / +0.01 | −0.19 / −0.25 | −0.13 / −0.25 |
| 2R | −0.13 / −0.13 | −0.12 / −0.01 | −0.20 / −0.26 | −0.20 / −0.17 |
| 3R | −0.25 / −0.23 | −0.14 / −0.16 | −0.23 / −0.29 | −0.09 / −0.22 |

Values are expectancy in R per trade after costs.

At a 1R target the win rate is about 50%, so before costs the sweep-and-reclaim has no edge in direction. No target setting is positive in the 2019–2023 period, so there is nothing to carry forward.

## What remains untested

The instructor lists three optional filters: 4h structure bias, momentum divergence (his paid "Easy Oscillator") and a 5–15m structure break. A single pre-registered filter round (4h higher-high/higher-low bias, judged on 2024–2026) is the only fair next step. Base rates this close to a coin flip leave little room for a filter to produce a real edge.

## R1: 4h trend filter (instructor's confluence #1), December 10, 2026

The rule was fixed in `README.md` before the run: 4h pivots (3 bars each side, confirmed); trade only with HH+HL / LH+LL. Deep Backtesting, entire history. A filter-off check run reproduced R0 exactly (272 BTC 1h trades). Expectancy is in R per trade after costs.

| Variant | BTC 1h | ETH 1h | BTC 15m | ETH 15m |
|---|---|---|---|---|
| R0 no filter | −0.22 (272) | −0.09 (277) | −0.12 (274) | −0.11 (277) |
| **R1a** with trend, skip neutral | **−0.26** (111), PF 0.63 | **−0.16** (117), PF 0.80 | **−0.32** (109), PF 0.64 | **−0.41** (119), PF 0.57 |
| R1b with trend, neutral both ways | −0.24 (224), PF 0.69 | −0.14 (236), PF 0.81 | −0.27 (221), PF 0.71 | −0.17 (236), PF 0.81 |
| R1a, 2024–2026 only | −0.20 (44) | −0.33 (47) | −0.17 (45) | −0.93 (48) |

Trade counts are in parentheses.

**Verdict: FAIL.** The 4h trend filter lowers expectancy in all 8 symbol/timeframe/variant cells compared with no filter. No year-by-year pattern holds: R1a BTC 1h was positive only in 2022 and 2025, and ETH 1h only in 2019 (two trades), 2022 and 2024.

Per the pre-registration, the pivot length is not tuned. Monday range has now failed both as stated and with the instructor's main confluence. The remaining confluences (paid Easy Oscillator divergence, 5–15m structure break) are add-ons to a base that is a coin flip before costs.
