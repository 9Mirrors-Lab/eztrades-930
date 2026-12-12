# Order-enabled NQ strategy: execution rounds, December 10, 2026

Script: `pine/DTE_NQ_Exec.pine`, saved in TradingView as **DTE_NQ_Exec**. Chart: `CME_MINI:MNQ1!` 1m, TradingView Deep Backtesting over the entire available history (Dec 12 2023 – Dec 10 2026, about 750 sessions). Costs: $0.62 per contract per side, 1 tick slippage, $250 risk per trade sized in MNQ contracts. Trade exports and analysis are in `rounds/`.

## What the strategy does

The strategy uses the trigger the instructor trades:
- **Trigger:** a swing is swept, then an opposite FVG is inverted in a V shape (within six bars) on the 1m, 2m, 3m or 5m timeframe. The highest timeframe that closes on the bar wins.
- **Entry:** on the inversion close. The window is judged by the bar's *close* time, so the 9:30 1m candle is eligible.
- **Exits:** stop 1 pt beyond the leg extreme, 1R target, flat at 11:00.
- **Daily limits:** stop after 1 win or 2 losses, 3 attempts maximum.
- **Execution timeframe:** independent of the chart timeframe. Each timeframe's signal is taken only on the 1m bar that shares its close time, so no lookahead.

## Why the board showed no trades

1. The 40-pt maximum stop rejected every setup. The instructor's own July 20 and July 21 winners had 75-pt and 61-pt stops, so the cap is now 120 pts and risk-based sizing keeps dollar risk fixed.
2. TradingView's default 100% margin silently rejected every MNQ order (one contract is about $53k notional against a $50k account). The fix is `margin_long/short = 0`.

## Acceptance cases (instructor's dated NQ replay)

| Date | Instructor | DTE_NQ_Exec | Result at 1R |
|---|---|---|---|
| Jul 21 | Short, 9:30 candle close 29,185, stop at its high | Short 9:30 1m at 29,185, stop 29,247.25 | Win, same candle |
| Jul 20 | Short, 2m close at 9:50, 29,117.75 | Short 9:46 1m at 29,160.25 (earlier, faster trigger) | Win, same direction, different candle |
| Jul 23 | Long, 30s trigger near 9:53 | Short 9:47 1m | Win, but opposite direction |

## Rounds

| Round | Change | Sample | Result |
|---|---|---|---|
| R0 | First working version, chart history only | Nov 16 – Dec 10 2026, 20 trades | 65% WR, PF 1.87, +$1,029. Too small to mean anything |
| R0-deep | Same, last 365 days | 326 trades | 46.9% WR, PF 0.87, −$4,140 (−8.3%), max DD 13.7% |
| R1–R3 | Feature run: 10R target, no daily caps, every entry tagged (TF, V bars, gap size, body, stop/ATR, swept session level, HTF FVG state, frozen 09:25 HTF delivery FVG, draw-on-liquidity distance, price vs RTH, midnight and prior close) | 1,039 trades | Targets from 0.5R to 3R re-simulated offline from each trade's favorable excursion; see below |
| R4 | Default settings, entire history | 940 trades | 49.6% WR, PF 0.93, **−$6,516 (−13%)**. 2024 −$4,488, 2025 +$1,230, 2026 −$3,005 |

Validation split: rules were searched on 2023–2025 and checked on 2026.

- **Bare trigger:** at every target from 0.5R to 3R, expectancy is −0.01 to −0.20R per trade after costs in 2026.
- **Single filters:** direction, timeframe, V bars, time of day, stop/ATR, swept level, HTF containment, HTF delivery, draw-on-liquidity, location. None is positive in both periods.
- **First trade of the day, after an overnight, 8 AM or prior-day level is swept:** +0.065R in 2023–2025, −0.068R in 2026.
- **Two-filter search:** across all 25-tag pairs, the ten best 2023–2025 combinations average −0.19R in 2026. That is worse than no filter (−0.13R): textbook overfitting.

## Conclusion

As coded, the V-shape iFVG trigger, the swept levels, the HTF delivery gaps and the draw-on-liquidity check produce no edge on three years of MNQ. Further tuning on these tags would only fit noise. The videos show selected winning trades. Three matched examples check the implementation; they are not evidence that the method has positive expectancy.

## What is still untested (in order)

1. **ES confirmation (U8, SMT).** It is the instructor's main discretionary filter and the largest component not yet modeled. Add `CME_MINI:ES1!` via `request.security`: ES at a same-direction FVG, not inverted, and the SMT label. Test it against the 2026 holdout as a single pre-registered change.
2. **LRL clusters (U4) and the protected/unprotected stop check (U6/U7).**
3. **Trade management** (BE at first structure, target = DOL). This needs bar-path data, not the max-excursion approximation used here.

Each change should be one round, judged on 2026 only, with the rule fixed before the run.
