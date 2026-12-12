# DTE (crypto): standalone test

This test is separate from Monday range and from the NQ work. It has its own script (`DTE_Crypto.pine`, saved in TradingView as **DTE_Crypto**) and its own results (`RESULTS.md`, `rounds/`).

Sources: the extraction ledger `../../reconstruction/03-SOURCE-EXTRACTION-LEDGER.md` (S## numbers below). The instructor calls the model **DTE**: **D**elivery from a higher-timeframe FVG, **T**arget = low-resistance liquidity into a draw, **E**xecution = V-shaped inverted FVG. "If one letter is missing, no trade" (S53).

## What this version adds over the NQ test

The NQ test (`../../reconstruction/08-NQ-EXECUTION-ROUNDS.md`) traded the bare trigger. This version adds the rules the ledger shows it left out:

| Rule | Source | NQ test | This test |
|---|---|---|---|
| Stop just beyond the inverted FVG / V candle, not the swing | S15, S36, S37, S53 | swing stop | **tight stop** (swing stop as secondary run) |
| Breakeven at first internal structure, if ≥0.5R away | S15, S59, S62 | none | yes |
| Delivery from an unmitigated 15m/1h/4h FVG, non-negotiable | S50, S53 | tag only | **required** |
| No trade inside an opposing 1h/4h FVG | S30, S41, S53 | tag only | **required** |
| LRL: ≥3 untapped swing points toward the target ("no LRL, no trade") | S48, S53, S59 | missing | **required** |
| Protected stop: the leg swept liquidity, and no untapped swing sits just beyond the stop | S45, S59, S63 | missing | **required** |
| Skip the first 5 minutes | S38 | traded the 9:30 bar | yes |
| One trade per day | S31 | up to 3 | yes |
| Crypto: never execute below 5m | S13 | 1m–5m | **5m** |
| Correlated-asset SMT (BTC ↔ ETH) | S05, S16 | missing | tagged in R0, tested as its own round |

## Rules for round R0 (fixed before the first run, December 10, 2026)

| Item | Coded as |
|---|---|
| Symbols | `BINANCE:ETHUSDT.P` (partner BTC) and `BINANCE:BTCUSDT.P` (partner ETH) |
| Chart / execution | 5m. Times in New York |
| Window | Monday–Friday only. Entry bar must **close** 09:35–11:00 ET. One trade per day. Flat at 12:00 ET |
| FVG | Bullish: low[i] > high[i-2]; bearish: high[i] < low[i-2] |
| **E**: trigger | A same-TF FVG opposite to the trade (bullish for a short) formed ≤6 bars earlier gets its first body close through its far edge. The oldest qualifying FVG is used. The inversion candle's body must be ≥50% of its range |
| Leg extreme | Highest high (short) / lowest low (long) from the FVG's first candle to the trigger |
| **D**: delivery | At 09:25 ET, freeze the nearest unmitigated bearish FVG above and bullish FVG below on 15m, 1h and 4h. A short needs the leg high to reach the bottom of a frozen bearish FVG on any of those TFs; a long mirrors this |
| **D**: permission | No short if the last closed 1h or 4h candle is inside an un-inverted bullish FVG on that TF; mirror for longs |
| Sweep | The leg extreme must exceed the highest high (short) / lowest low (long) of the 30 bars before the leg |
| Stop (primary R0a) | Short: max(inversion candle high, top of the inverted FVG) + 0.02% of price. Long mirrors |
| Stop (secondary R0b) | Leg extreme + 0.02% |
| Risk bounds | Skip if stop distance < 0.10% or > 2.0% of price |
| **T**: LRL | 5m pivots (2 bars each side) from the last 8 hours, still untapped at entry. A short needs **≥3 untapped pivot lows between 0.2R and 2R below entry**; a long mirrors |
| Protected stop | No untapped 5m pivot high (short) / low (long) within 0.5R beyond the stop |
| Target | 1R |
| Breakeven | If the nearest untapped pivot on the target side is 0.5R–1R from entry, the stop moves to entry once price trades through it |
| SMT tag | The leg took the 30-bar extreme on the traded symbol but not on the partner (or the reverse). Recorded, **not** used in R0 |
| Costs / sizing | 0.05% per side, 2-tick slippage; $500 risk per trade; R = net P&L / $500 |

Each trade's comment records the tags (TF of delivery, LRL count, SMT, breakeven level) for later rounds.

## Pass / fail (fixed before the run)

- **Pass:** expectancy ≥ +0.15R and profit factor ≥ 1.3 on **both** ETH and BTC over the full Deep Backtest history, **and** positive on both in 2024–2026, with ≥100 trades per symbol.
- **Too few trades:** fewer than 100 trades on a symbol. Then results are reported but not judged, and no rule is loosened to get more trades.
- **Fail:** anything else.

Later rounds change one rule at a time, chosen on 2019–2023 and checked on 2024–2026.
