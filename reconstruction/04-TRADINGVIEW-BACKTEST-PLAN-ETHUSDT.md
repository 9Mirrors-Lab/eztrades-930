# Plan: Backtesting DTE on ETH/USDT in TradingView (via the TradingView MCP)

**Goal:** Test whether the reconstructed DTE rules (`02-DTE-PAPER-PLAYBOOK.md`, `dte-rules.yaml`) have an edge on **ETH/USDT**. I (Claude) drive TradingView Desktop through the `tradingview` MCP: write Pine, compile, run the Strategy Tester, read the trades, and verify setups in Bar Replay.
**Status:** Plan only. Nothing has been run yet.
**Research / paper only.**

---

## 1. What changes when moving from NQ to ETH/USDT

The instructor says the model works on crypto. He trades BTC and ETH and uses BTC/ETH as the SMT pair [S05, S16, S24]. The NQ-specific pieces still need re-mapping:

| NQ rule | ETH/USDT adaptation | Basis |
|---|---|---|
| Validator ES ("spot to distribute", SMT) | **BINANCE:BTCUSDT** | [S05, S16, S32] BTC/ETH named as the crypto correlated pair |
| Execution 30s–3m | **Execution floor 5m on crypto** (3m tested as a variant) | [S13] "when I'm trading crypto I don't go below a 5-minute"; [S24] 3–5m for the 10 AM PO3 on BTC |
| Delivery 15m/30m/1h/4h (5m for continuation) | Shift up one notch: **1h/4h primary, 30m/15m allowed**, 15m only for continuation | Keeps the "HTF vs LTF" ratio when the trigger is 5m [S24: 1h–4h FVG when the entry TF is higher] |
| Key open 9:30 ET | **Keep NY 9:30 ET** (crypto reacts to the US open), plus **Asia 20:00 ET** and **London 02:30–03:30 ET** as separate cohorts | [S17] "I don't care whether you're trading … crypto … you want to be trading at the New York open"; [S25, S55] |
| 8 AM CR (pre-market accumulation) | Keep the **08:00–08:59 ET** range as the accumulation box; Asia/London ranges as externals | Same time logic; tested as hypothesis H7 |
| PDH/PDL (RTH) | **Prior UTC-day** H/L (crypto has no RTH). The NY-day variant is logged | OP |
| Data H/L (8:30 news) | Keep (US macro moves crypto) | [S17] |
| NWOG | Drop (crypto has no weekend gap) | n/a |
| Costs (MNQ commission) | **Taker fee + slippage in %** (e.g., 0.05% per side placeholder, plus 1 tick) | Replace with your actual venue fees |
| 1:1, done after a win, max 2 losses | Unchanged | [S68, S69] |

**Second track, the swing PO3 variant.** The instructor's own crypto example runs the same model on **1h entries with 4h–12h delivery** [S24]. That gives years of history and avoids the bar-depth problem (§3). It runs as a parallel study.

---

## 2. Architecture

```
dte-rules.yaml ──► Pine v6 library of detectors (indicator) ──► visual verification in Bar Replay
                                   │
                                   ▼
                 Pine v6 strategy "DTE_ETH" (models M1–M4, cohorts as inputs)
                                   │  pine_set_source → pine_smart_compile → pine_get_errors
                                   ▼
          Strategy Tester ──► data_get_strategy_results / data_get_trades / data_get_equity
                                   │
                                   ▼
        trades exported to paper-trade-journal.csv format ──► analysis (R, WR ex-BE, CIs, ablations)
```

**Tools I'll use:**

| Purpose | MCP tools |
|---|---|
| Launch and health | `tv_launch`, `tv_health_check`, `chart_get_state` |
| Layout | `chart_set_symbol`, `chart_set_timeframe`, `pane_set_layout` (2 panes: ETH + BTC), `pane_set_symbol` |
| Code | `pine_new`, `pine_set_source`, `pine_smart_compile`, `pine_get_errors`, `pine_get_console`, `pine_save` |
| Runs | `indicator_set_inputs` (parameter/cohort variants), `data_get_strategy_results`, `data_get_trades`, `data_get_equity` |
| Verification | `replay_start`, `replay_step`, `replay_status`, `capture_screenshot`, `data_get_pine_labels`/`boxes`/`lines` (read detector output) |
| Supplementary data (shallow) | `mcp-tv-get-ohlcv` from the data MCP, for spot-checks only |

---

## 3. The data-depth constraint (decides feasibility)

What I measured today:
- Data API: ETHUSDT 1m ≈ 12.7k bars (~9 days).
- Data API: BTCUSDT 15m ≈ 5.4k bars (~57 days). ETHUSDT 15m should be similar.
- Data API: 5m requests timed out.

The Strategy Tester's depth depends on your **TradingView plan**. Without **Deep Backtesting**, an intraday chart only tests the most recent N bars (N is set by the plan). For example, 20k bars on 5m ≈ 69 days, which yields only about 15–20 DTE setups. That is far short of the **≥50 strict trades** the playbook requires.

| Option | Depth | Fit |
|---|---|---|
| **A. Deep Backtesting** (Premium+), 5m chart | Many months to years | **Best.** Full NY-open DTE test |
| B. Rolling windows without Deep Backtesting | ~2 months per run; can't move the window back | Too few trades; forward accumulation only |
| C. **Swing PO3 variant** on 1h | Years | Doable on any plan; tests the logic, not the 9:30 intraday model |
| D. Bar Replay (manual, me stepping bars) | Any date replay supports | Slow (~10–15 min per session); used for **verification** and the discretionary cohort, not the main sample |

**Recommendation:** use A if your plan has Deep Backtesting. Otherwise use C as the main statistical test, plus a 60–90 day intraday run with D as a qualitative check.

---

## 4. Phases and gates

### Phase 0: Setup (≈15 min)
1. `tv_launch` TradingView with CDP. Run `tv_health_check`.
2. Two-pane layout: `BINANCE:ETHUSDT` (main) and `BINANCE:BTCUSDT` (validator), chart TF 5m, exchange timezone set to **America/New_York**.
3. Record your plan tier, whether Deep Backtesting is available, the bar depth on 5m/1h, and the spot-vs-perp choice (`ETHUSDT` vs `ETHUSDT.P`).

**Gate:** connection OK, and a depth decision made (Option A or C).

### Phase 1: Detector library (indicator, no trades)
Build `DTE_Detectors_ETH` in Pine v6. Each detector maps one-to-one to a section of the playbook:
- **FVGs** on 15m/30m/1h/4h via `request.security` with `lookahead_off`, using only **confirmed** HTF bars (no repaint). Track mitigated/inverted state.
- Trigger FVGs on 5m (and 3m in the variant).
- **Session levels:** Asia, London, 08:00 CR, prior-day H/L, data-candle H/L (news dates as an input list).
- **Pivots and LRL clusters:** ≥3 failure swings, `eq_tol` and `cluster_tol` relative to ATR. Swept-state tracking.
- **Sweep vs run**, **protected extreme**, **unprotected-stop flags**.
- **Direction permission** (containing-FVG logic, attack/defend rule), plus DOL scoring.
- **BTC validator:** BTC inside a same-direction FVG, not inverted, no liquidity at its stop. SMT external/internal labels.
- Labels and boxes on the chart so I can read them with `data_get_pine_labels`/`boxes`.

**Verification:** 10 calibration sessions in Bar Replay, with screenshots. For each, I check every detector against the written definitions and log disagreements in `calibration-notes.md`.

**Gate:** ≥90% detector agreement on the calibration set. Fix bugs only. **No tuning to outcomes.**

### Phase 2: Strategy engine
Build `DTE_Strategy_ETH`:
- Models **M1 Judas, M2 Failed Judas, M3 Continuation, M4 Macro reversal** as toggles.
- Entry on bar close (`process_orders_on_close=true`). Stop modes S1/S2, target modes T-1R/T-LRL, BE modes.
- Daily limits (1 win / 2 losses / 3 attempts), time stop.
- Cohorts as inputs: STRICT, D-ALT, EXT, ASIA, LONDON, FR.
- Fees and slippage as inputs.
- Every trade carries a comment string encoding its checklist flags, so `data_get_trades` gives an auditable journal.

**Engine audit:** pick 20 random trades plus 20 random **shadow** signals that were filtered out. Replay each one and confirm the engine did what the rules say.

**Gate:** ≤1 discrepancy out of 40. Otherwise fix and repeat.

### Phase 3: Runs (parameters frozen)
| Run | Purpose |
|---|---|
| R0 Baseline STRICT, NY 9:31–10:10, 5m, T-1R, BE-none, S1 | **H1 confirmatory** |
| R1 In-sample / out-of-sample split (older 60% / newer 40%) | Overfitting check |
| R2–R9 Ablations: LRL off / protected-stop off / BTC check off / delivery FVG vs D-ALT / EXT window / 3m trigger / BE-first-structure / T-LRL | H2–H10 (exploratory) |
| R10 Asia 20:00 and London cohorts | Session comparison |
| R11 Swing PO3 variant (1h entry, 4h–12h delivery) | Option C |
| R12 Base-rate study: 08:00 CR double-break %, first-side-taken | H7 |
| R13 1m-pivot ablation (recent ~70–140 days; 1m chart or `request.security_lower_tf`) | Pivot-TF sensitivity |

### Phase 4: Analysis and report
- Per run: N, W/L/BE, WR excluding BE, expectancy in R after fees, a bootstrap CI, max drawdown in R, trades/week, per-model splits.
- Pass/fail per the playbook's pre-registered rules (§9).
- Output: `05-ETH-BACKTEST-RESULTS.md`, plus the trades CSV in the journal format.

### Phase 5 (optional): Forward paper
Run the strategy live as alerts (`alert_create`) for 40 sessions. Compare with Phase 3.

---

## 5. Known risks and mitigations

| Risk | Mitigation |
|---|---|
| **Repainting** from HTF `request.security` | Use only confirmed HTF bars (`[1]` with `lookahead_off`). The replay audit checks this |
| "Highest-TF FVG in leg" needs lower TFs than the chart | 5m chart with a 15m/30m scan above it. A 3m chart variant gives a 5m-vs-3m comparison |
| Pine object limits (500 boxes/labels) | Draw only the active session's objects. Keep state in arrays |
| Discretion can't be coded ("obvious", "displacement") | Frozen numeric defaults from the YAML. The sensitivity sweep is reported, never optimized |
| Small sample | The depth decision (§3). No verdict below 50 STRICT trades |
| Crypto ≠ NQ (24/7, no RTH open, different liquidity) | Treat the ETH results as a **test of the transfer**, not of the original claim |

---

## 6a. Confirmed decisions (2026-10-27)
- **Deep Backtesting: available** → **Option A** (5m intraday DTE, full sample) is the main test. Option C (1h swing PO3) is still run as R11.
- **MCP roles:**
  - `tradingview` = TradingView Desktop over CDP (localhost:9222). It handles chart control, Pine, Strategy Tester, and replay, and is the **primary** tool.
  - "TradingView OG" = TradingView's official MCP (`mcp-tv-*`: market data, screener, alerts, watchlists; ~100 requests/min). It handles **supplementary** data and alerts for the Phase 5 forward test.
- **Instrument:** `BINANCE:ETHUSDT.P` (the perpetual, already on the chart). Validator `BINANCE:BTCUSDT.P`.
- **Phase 0 results (done 2026-10-27):**
  - CDP connected. Chart is `BINANCE:ETHUSDT.P` on 5m, timezone **America/New_York**. The layout was cleaned to Volume plus OnlyWicks only.
  - The probe strategy `DTE_Probe_Depth` (one trade per day at 09:35 ET) was saved and run:
    - Default range: Aug 16 – Oct 27 2026 (~72 days).
    - **Deep Backtesting "Entire history": Nov 27 2019 – Oct 27 2026** on 5m, 2,527 probe trades (~7 years). That's enough for in-sample/out-of-sample splits.
  - **Extraction:** the MCP's `data_get_strategy_results` / `data_get_trades` return empty ("No strategy found"), even in normal mode. Scraping the report panel's text via `ui_evaluate` works. Deep-mode trades only appear in the report table.
  - **Pipeline decision:** the strategy computes its own R-based DTE metrics and cohort splits into a `table` (read with `data_get_pine_tables`) and per-trade `log.info` lines (read with `pine_get_console`) for audit sampling. The report panel is scraped for TradingView's own stats.
  - The probe was removed from the chart afterwards. The saved script stays in the Pine library.
  - The original Manipulation X indicator is no longer available, so the detectors are calibrated against the written rules only.

## 6b. Phase 1 progress (2026-10-28)
**Built:** `pine/DTE_Detectors_ETH.pine` (indicator, Pine v6, ~650 lines). It is saved in TradingView as `DTE_Detectors_ETH`, compiles clean, and is on the 5m ETHUSDT.P chart. It runs without runtime errors, and its state table can be read with `data_get_pine_tables(study_filter="DTE_Detectors")`.

**Detectors → playbook sections:**
| Detector | Section | Notes |
|---|---|---|
| HTF FVGs (ETH 15m/30m/1h/4h/D; BTC 5m/15m/30m/1h/2h/4h) | §1.1 | `request.security(expr[1], lookahead_on)` = last **closed** HTF bar only (non-repainting). Min size 0.10 × ATR14 of that TF. Mitigated = later wick touches the proximal edge. Inverted = HTF close beyond the distal edge, then removed. Max 12 tracked per TF |
| Trigger FVGs + V-shape iFVG | §1.8 | Chart TF. Min = max(0.005% of price, 0.25 × median range 20). Label shows V bars, V-tight, displacement ✓/✗; auto-skip > 10 bars |
| Session levels | §1.3 | Asia 20:00–24:00, London 02:00–05:00, 8 AM CR 08:00–09:00, PD (input: **UTC day** default / NY day / NY RTH), Data H/L (input date list + release time), 9:30 wick |
| Pivots, EQH/EQL, LRL | §1.2, §1.4 | Pivots on the chart TF (5m, k=2). eq_tol = max(0.015% of price, 0.10 × ATR5); perfect = max(0.0075%, 0.05 × ATR5); LRL = ≥3 untaken failure-swing pivots within 1.0 × ATR5 and 120 min |
| Sweep vs run → protected extreme | §1.2, §1.6 | Close back within 3 bars and no new same-direction trigger FVG beyond the level = SWEEP, else RUN. A SWEEP whose extreme sits inside a same-direction 15m–4h FVG is PROT (highest TF recorded) |
| Unprotected-stop flags | §1.6 | Shown for the latest protected low/high using a hypothetical R = distance from the current close |
| Direction permission | §3 | B/R containing sets → LONG / SHORT / wedge / conflict / OPEN. Attack/defend: a lower-TF FVG counts as "defending" when an LRL cluster sits at its distal edge (± eq_tol, within 1 × ATR5) |
| DOL scoring | §2 Read 3 | Point table as written. BOTH_WAIT if the gap is < 2 or both sides ≥ 5 (the "price mid-range" qualifier is not coded) |
| BTC validator + SMT | §1.7 | Tap of a non-inverted BTC FVG in the current/previous bar; stop-side check is **provisional** (window 0.5 × BTC ATR beyond the BTC 6-bar extreme; the engine will rescale by R). SMT = ETH took a low/high while BTC held its last pivot (or the reverse); `ext` if a session level was taken; tagged `<9:40` |

**ETH re-maps (OP, frozen):** the NQ point floors become % of price (1 pt ≈ 0.005% of NQ): trigger 0.005%, eq_tol 0.015%, perfect 0.0075%. ATR5 = ATR14 on the bar closing 09:25 ET.

**Gap decisions (2026-10-28):** TradingView caps lower-timeframe requests at 100K–200K intrabars by plan (≈70–140 days of 1m), so a 1m feed cannot cover the 7-year history.
1. **Pivots/LRL: 5m for the main test** (the YAML allows 5m). A **1m-pivot ablation** runs on the recent window that 1m data covers, added to Phase 3 as R13.
2. **Data candle and 9:30 wick: the 5m bar** (ETH re-map, OP). These levels are wider than the 1m candle the source describes.
3. "Unmitigated at 09:25", manipulation leg, "taking vs adding", and LRL location (between entry and DOL) are engine-level. They land in Phase 2.
4. **Speed: checked 2026-10-28, passes.** `pine/DTE_SpeedTest_ETH.pine` (saved in TradingView as `DTE_SpeedTest_ETH`) is the full detector stack as a strategy plus one marker trade per day at 09:35 ET that reads every detector output. Deep Backtesting, Entire history: **Nov 27 2019 – Oct 28 2026, 2,528 marker trades** (= Phase 0's 2,527 through Oct 27 + today), so the stack computed on every day. It finished in under ~2.5 min with no runtime or time-limit errors (only the standard `barstate.islast` warning). The Phase 2 engine adds its own logic on top, so re-check speed once it exists.

**MCP pitfall found:** `pine_new` does **not** create a script. It only replaces the text of whatever script is open, and saving then overwrites that script. It overwrote the saved `DTE_Probe_Depth` once. That was restored from the transcript (source in `pine/DTE_Probe_Depth.pine`; TradingView v4). New scripts must be created via the editor menu → Create new → Indicator/Strategy. `pine/push-source.mjs <file>` pushes a local file into the open editor over CDP.

**Still open for the Phase 1 gate:** the 10 Bar Replay calibration sessions with ≥90% detector agreement, logged in `calibration-notes.md`. Not started.

## 6. Open decisions for you
1. **TradingView plan:** do you have **Deep Backtesting** (Premium or higher)? This decides Option A vs C.
2. **Instrument:** Binance **spot** `ETHUSDT` or **perpetual** `ETHUSDT.P` (fees and funding differ)? Default: perpetual, since that's what most traders execute on.
3. **"tradingviewOG" =** the `tradingview` Desktop/CDP MCP (chart control, Pine, Strategy Tester, replay). I'm assuming that one. The `mcp-tv-*` data MCP is only for supplementary data.
4. **Fees:** your actual taker/maker rate.

## 7. Effort estimate
- Phase 0: ~15 min.
- Phase 1: the detector library is the bulk of the work. Expect several compile/verify iterations and about 10 replay calibration sessions.
- Phase 2: engine plus a 40-case audit.
- Phase 3: each run takes minutes once the engine is verified.

Phases 1–2 are where the correctness risk is, so they get the gates.
