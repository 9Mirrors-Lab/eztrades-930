# Monday Range (crypto): standalone test

This test is separate from the DTE / NQ work. It has its own script (`MR_Crypto.pine`, saved in TradingView as **MR_Crypto**) and its own results (`RESULTS.md`, `rounds/`).

Source: [A-RP4snJMa0](https://www.youtube.com/watch?v=A-RP4snJMa0), local transcript `../../transcripts/A-RP4snJMa0.md`. The instructor says he trades it on BTC, ETH and SOL on 15m–1h, and claims a backtested profit factor of 2–3 and 3–4R per month on Bitcoin.

## Rules as stated by the instructor

| # | Rule | Quote |
|---|---|---|
| 1 | Let Monday's range form. Do not trade Monday or the weekend. | "we're letting the Monday candle close" |
| 2 | Trade Tuesday–Thursday only. | "looking for deviations of the lows or the Monday highs from Tuesday through Thursday" |
| 3 | A **sweep** of the Monday high or low, then a **reclaim** back into the range. A displacement or breakdown through the level is not a setup. | "a small move down and then an instant reclaim" |
| 4 | Enter on the reclaim. | "This would be our entry as we're reclaiming the Monday range" |
| 5 | Stop at the sweep swing. | "Stop loss at that swing high" |
| 6 | TP1 internal; TP2 the opposite Monday extreme. | "Monday range lows as our second take-profit" |
| 7 | Move to breakeven at mid-range. | "moving stops to break even at the mid-range" |
| 8 | First signal of the week only. | "I only take the first signal off of the Monday range" |
| 9 | Manage or close positions before the weekend. | "closing our positions, managing our risk before the weekend" |
| 10 | Optional confluences: 4h structure bias, momentum divergence, 5–15m structure break. | "This is profitable on its own" |

## How the rules are coded for round R0 (fixed before the first run)

These choices fill gaps the instructor left open. They are not changed after seeing results.

| Item | Coded as | Why |
|---|---|---|
| Monday | Monday 00:00–24:00 **UTC** (Binance daily candle) | Crypto daily candles are UTC |
| Chart | 1h; 15m run as a second test | His stated 15m–1h |
| Sweep | Any trade beyond the Monday high or low during Tue–Thu UTC | Rule 3 |
| Displacement filter | If **more than 3** consecutive 1h closes sit beyond the level, that side is dead for the week | "small move… instant reclaim" |
| Reclaim / entry | First close back inside the range after a sweep, at that bar's close | Rule 4 |
| Stop | Most extreme price since the sweep began | Rule 5 |
| Target | Opposite Monday extreme, full position (no TP1, since "internal" is undefined) | Rule 6 |
| Breakeven | Stop moves to entry once price trades through the Monday midpoint | Rule 7 |
| Frequency | One trade per week per symbol | Rule 8 |
| Weekend | Any open trade closes at Friday 24:00 UTC | Rule 9 |
| Filters | None in R0 | He says the base system is profitable on its own |
| Costs | 0.05% per side (Binance taker), 2-tick slippage | Realistic for market orders |
| Sizing | Fixed $500 risk per trade; results reported in R | Comparable across symbols |

## Pass / fail (fixed before the run)

- **Pass:** expectancy ≥ +0.15R after costs and profit factor ≥ 1.3, on **both** BTC and ETH, over the full Deep Backtest history, with at least 100 trades per symbol.
- **Weak:** positive on one symbol only, or positive but below those thresholds.
- **Fail:** expectancy ≤ 0 on both.

Filters (rule 10) are tested only after R0, one per round, choosing on 2019–2023 and checking on 2024–2026.

## Round R1: 4h trend filter (fixed before the run, December 10, 2026)

Instructor: "If you are in a clear uptrend on a 4hour time frame, making higher highs and higher lows with some clear targets above, then only look for longs."

| Item | Coded as |
|---|---|
| Swing points | 4h pivot highs/lows with 3 bars on each side, confirmed only after the 3 right-hand bars close (no lookahead) |
| Uptrend | Last confirmed pivot high > the one before it **and** last confirmed pivot low > the one before it |
| Downtrend | Both lower |
| Neutral | Anything else |
| Primary rule (R1a) | Longs only in an uptrend, shorts only in a downtrend, **no trade when neutral** |
| Secondary rule (R1b) | Same, but neutral allows both directions |
| State used | The 4h trend as of the last closed 4h bar at entry |

Everything else is unchanged from R0. Runs: BTC and ETH, 1h and 15m, entire history.

**Pass:** expectancy ≥ +0.15R and profit factor ≥ 1.3 on both BTC and ETH (same timeframe), with 2024–2026 also positive on both. No further parameter changes are allowed in this round. In particular, the pivot length is not tuned.
