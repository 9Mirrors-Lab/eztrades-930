# Crypto strategy tests (ETH / BTC)

Each strategy lives in its own folder, with its own TradingView script, rules, results and raw trade exports. Nothing is shared between them.

| Folder | Strategy | TradingView script | Status |
|---|---|---|---|
| `monday-range/` | Instructor's Monday range sweep-and-reclaim (A-RP4snJMa0) | MR_Crypto | R0 and R1 (4h trend filter) done: **both fail** (see `monday-range/RESULTS.md`) |
| `dte-crypto/` | DTE model adapted to crypto, with the missing rules (tight stop, breakeven, three-swing filter, protected stop, BTC/ETH confirmation) | DTE_Crypto | R0 done: **fail** (see `dte-crypto/RESULTS.md`) |

The NQ work stays in `../reconstruction/` (`08-NQ-EXECUTION-ROUNDS.md`).

Shared tooling:
- `push-visible.mjs` loads a `.pine` file into the visible Pine editor.
- `../reconstruction/pine/deep-run.mjs` pulls the Deep Backtesting trade list.
