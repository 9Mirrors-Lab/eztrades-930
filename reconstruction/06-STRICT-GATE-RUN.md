# STRICT entry diagnostic, December 10, 2026

[TradingView test layout](https://www.tradingview.com/chart/kI9EHaVv/). Run DTE_Gates_Diag with default inputs on BINANCE:ETHUSDT.P, five minutes, using BINANCE:BTCUSDT.P for confirmation. The counts below are cumulative passes read from the strategy's Data Window over loaded chart history. The long and short columns start from the same 592 eligible bars.

| Conditions applied through | Long | Short |
|---|---:|---:|
| Entry window | 592 | 592 |
| Direction permission | 174 | 191 |
| Draw on liquidity | 95 | 85 |
| Liquidity cluster of at least three | 27 | 13 |
| Fresh protected stop | 25 | 5 |
| No unprotected flags | 18 | 4 |
| BTC same-direction tap | 18 | 4 |
| BTC stop-flag check | 14 | 0 |
| Directional inverse fair value gap | 0 | 0 |
| V-shape, displacement and risk cap | 0 | 0 |

The directional inverse fair value gap appeared independently on 21 long bars and 26 short bars. None overlapped the 14 remaining long candidates. The earlier BTC stop-flag check eliminated the four remaining short candidates. These observations depend on gate order and sample. The MCP trade reader did not recognize the attached strategy, so the evidence here is the gate plots. The October deep-backtest result is recorded separately in 05-BACKTEST-STATUS.md.

Next replay test: inspect whether a valid long gap trigger follows one of the 14 candidate bars while the setup is still valid. Log the delay and invalidation before changing timing rules. Record shorts separately and inspect the four BTC stop flags.

## Follow-up on delayed confirmation and BTC short flags

DTE_Trigger_Followup reproduced all 14 long and four short candidate bars in the same chart sample. Each long candidate kept its original buffered stop. Starting on the next five-minute bar, the diagnostic checked window expiry, stop touch, stop age, then bullish inversion, in that order. It allowed other setup conditions to lapse while waiting, making this a permissive screen. Candidate bars can represent overlapping setups.

Eight long candidates touched the stop first. Six reached the end of the entry window. None expired on stop age or registered a later bullish inversion before those cutoffs. Among the four shorts, three had a BTC pivot high in the flagged zone above the BTC leg high, one had an unmitigated bearish BTC gap in that zone, and none had both. These are signal diagnostics on loaded bars, with no simulated orders.
