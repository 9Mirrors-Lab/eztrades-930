# EZ Trades DTE: reconstruction pack

Read in this order:

1. `01-DTE-RECONSTRUCTION.md`: source audit, canonical vocabulary, extracted rules by category, hidden-logic reconstruction (sequence, dependency graph, HTF/LTF roles, mandatory vs optional), contradiction/ambiguity audit, and core-edge analysis. Every claim cites S01–S69.
2. `02-DTE-PAPER-PLAYBOOK.md`: frozen, testable paper-trading rules. It covers operational definitions, the pre-market routine, direction permission, models M1–M4, stops/targets/limits, fill realism, the test protocol, and the hypotheses.
3. `dte-rules.yaml`: machine-readable twin of the playbook (all parameters, with provenance I vs OP).
4. `paper-trade-journal.csv` and `pre-market-read.csv`: logging templates (one row per trade / per session).
5. `03-SOURCE-EXTRACTION-LEDGER.md`: raw per-video notes (the evidence trail).

Research and paper testing only.
