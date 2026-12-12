# ETH DTE backtest: status as of the last session (Oct 28, 2026)

Recovered from the Claude Code session `8df22604-3b38-494c-900a-9225fee550f3`
(worktree `eth-dte-tradingview-backtest-a01474`). This is a status note, not a results report.

## Done
- **Phase 0:** setup. Deep Backtesting reaches Nov 27 2019 – Oct 28 2026 on `BINANCE:ETHUSDT.P` 5m. `BINANCE:BTCUSDT.P` is the validator.
- **Phase 1:** `pine/DTE_Detectors_ETH.pine` (FVGs, pivots, LRL clusters, DOL scoring, direction permission, BTC/SMT validator).
- **Phase 2:** `pine/DTE_Strategy_ETH.pine`, a Pine v6 strategy on top of the detectors:
  - 0.5% risk per trade, 1R target, protected stop with buffer
  - BTC validator gate
  - daily limits: 1 win, 2 losses, 3 attempts
  - flat at 11:00 ET
  - 0.05% taker commission plus slippage

## Result
- **R0 baseline STRICT, full history (about 2,500 sessions): zero trades.**
  - TradingView reports "Trades are required to see strategy report", and `data_get_trades` returned an empty list.
  - Likely cause: STRICT needs 6+ conditions true on the same 5m bar inside the 09:31–10:10 ET window.
  - The conditions are direction permission, DOL side, LRL ≥ 3, a protected stop formed in the last 60 min, the BTC validator tapping a same-direction FVG, and a V-shape iFVG trigger with displacement.
  - Suspects are the same-bar BTC-tap requirement and the 60-minute stop-freshness window.
  - There are no win rate, R or drawdown numbers.

## Known simplifications in the strategy script
- M1–M4 are not gated separately. Any bar passing the universal checks can enter either way.
- The "nothing protected before 1R" target-side check is not implemented.
- Slippage is a flat input, not the time-of-day 1/2-tick rule from the playbook.

## Next step (not confirmed done)
- `pine/DTE_Gates_Diag.pine` exists. It counts each STRICT gate separately to find what starves the funnel, then a relaxed R0b variant would be run.
- I found no output from that diagnostic.
