# DTE Method: Precise, Testable Paper-Trading Playbook

**Status:** v1.0 (frozen rules for testing). **Paper/replay only.** This is a research protocol for testing whether the reconstructed rules have an edge. It is not trading advice.
**Derived from:** `01-DTE-RECONSTRUCTION.md` (sources `[S##]`). Machine-readable twin: `dte-rules.yaml`. Logs: `paper-trade-journal.csv`, `pre-market-read.csv`.

**How to read this document.** Every rule is either **[I]** = the instructor's rule (cited), or **[OP]** = my operationalization of an instructor concept he never quantified. Every [OP] has a default and a sensitivity range in the YAML. **Do not change defaults mid-test.** Change them only between pre-registered test runs.

---

## 0. Scope and fixed settings

| Setting | Value | Basis |
|---|---|---|
| Chart instrument | NQ continuous front month (e.g., `CME_MINI:NQ1!`) | [I] S62 |
| Paper execution instrument | MNQ ($2.00 per index point; tick 0.25 = $0.50) | [I] S62 |
| Validator | ES continuous (`CME_MINI:ES1!`) on a synced side-by-side layout | [I] S54, S55 |
| Timezone | America/New_York (ET) for everything | [I] |
| Primary trading window | **New entries 09:31:00–10:10:00 ET** | [I] S55, S69 |
| Extension cohort | 10:10–11:00 entries, **logged separately** (cohort `EXT`) | [I] S31, S38 |
| Hard time stop | Flat by **11:00 ET** | [I] S49, S62 |
| Optional cohort | Asia open Judas 20:00–20:30 ET (cohort `ASIA`), only after the NY cohort reaches n≥30 | [I] S55, S66 |
| Days excluded | Exchange holidays and half days; FOMC/CPI/NFP days are *included* but tagged `news_day` (he trades NFP days [S50]); scheduled presidential speeches during the window are tagged `speech` and skipped | [I] S08, S09 |
| Timeframes needed | D, 4h, 1h, 30m, 15m, 5m, 3m, 2m, 1m, 30s, 15s | [I] S52, S62, S66 |

---

## 1. Operational definitions (frozen for v1.0)

Notation: `ATR5` = 14-period ATR on NQ 5m at 09:25 ET. `MR_tf(20)` = median candle range of the last 20 bars on the trigger timeframe. `pt` = NQ index point.

### 1.1 Fair value gap [I] S62
- **Bullish FVG** completes at bar *i* when `low[i] > high[i-2]`. Zone = `[high[i-2], low[i]]`. Proximal edge = top; distal edge = bottom.
- **Bearish FVG** completes at bar *i* when `high[i] < low[i-2]`. Zone = `[high[i], low[i-2]]`. Proximal = bottom; distal = top.
- **Minimum size [OP]:**
  - HTF FVG (≥15m): ≥ 0.10 × ATR of that TF.
  - Trigger FVG (≤5m): ≥ max(1.0 pt, 0.25 × MR_tf(20)). This is "noticeable; I don't have to squint" [S40, S53].
- **Mitigated [OP]:** any later bar's wick touches the proximal edge. **Unmitigated at T** = no touch between formation and T.
- **Inverted / disrespected [I]:** a **candle body close** beyond the distal edge, on the FVG's **own** timeframe. Wicks do not count [S62].
- An FVG stays a valid delivery/condition zone until it is inverted.

### 1.2 Swings and structure [OP]
- **Pivot high** on TF X: bar high > highs of the `k` bars on each side. Default `k = 2` on 1m (confirmed 2 bars later). Range {1, 2, 3}. **Pivot low** is the mirror.
- **Swept / tapped:** price trades beyond a level by ≥ 1 tick.
- **Sweep vs run [I] S62:** after taking a level, a **sweep** closes back on the original side within 3 bars of the trigger TF *and* prints no new same-direction FVG beyond the level. Otherwise it is a **run**.
- **CISD/MSB [I] S62:** a body close beyond the most recent opposite pivot that created the last extreme. Logged as a booster only (C20).

### 1.3 Liquidity levels (pre-mark at 09:25) [I] S49, S62, S65
| Level | Definition |
|---|---|
| Asia H/L | 20:00–00:00 ET high/low (prior evening) |
| London H/L | 02:00–05:00 ET high/low |
| 8 AM CR H/L | High/low of the 08:00–08:59 ET 1h candle |
| PDH/PDL [OP] | Prior **RTH** (09:30–16:00) high/low. The instructor is ambiguous; logged so a full-session variant can be compared |
| Data H/L | High/low of the first 1m candle at the release time of a red-folder event (e.g., 08:30) |
| 9:30 wick | High/low of the 09:30 1m candle (marked once it closes) |
| NWOG | Friday 17:00 close to Sunday 18:00 open gap. Used as a DOL on Monday only [S41] |
| Untapped HTF FVGs | Unmitigated 15m/30m/1h/4h FVGs within 2 × ATR5 of price |

### 1.4 Equal highs/lows, failure swings, LRL [I] S48, S55, S59; thresholds [OP]
- **Equality tolerance** `eq_tol = max(3 pt, 0.10 × ATR5)`. **Perfect equal** = within `max(1.5 pt, 0.05 × ATR5)` [S28: "within a few points"].
- **Relative EQH/EQL** = two untapped pivots within `eq_tol`. **Triple** = three.
- **Failure swing:** pivot P_j that does **not** exceed the previous pivot P_{j-1} by more than `eq_tol` (S58: a high "slightly above" an earlier one that doesn't take the main high still "adds to generation").
- **LRL (low-resistance liquidity)** toward a target = a sequence of **≥3** pivots (1m by default; 30s or 5m also qualify), all of which:
  1. are failure swings relative to their predecessors,
  2. are **untapped** at decision time,
  3. are **clustered**: max − min of the pivot prices ≤ `cluster_tol = 1.0 × ATR5`, and they formed within the last 120 minutes,
  4. lie **between** the entry and the HTF DOL, or *are* the DOL.
- **Not LRL:** fewer than 3 touches; any pivot in the set has already been swept; an uneven "staircase" whose spread exceeds `cluster_tol` [S59].
- LRL counts are logged (3, 4, 5+) because 4–5 is claimed to be the high-probability tier [S58].

### 1.5 Delivery [I] S50, S53, S66
- **Delivery FVG** = an FVG of TF ∈ {4h, 1h, 30m, 15m} (**5m allowed only for the Continuation model**) whose direction matches the trade, and which the **manipulation leg's extreme penetrated** (the low dips into a bullish zone, or the high into a bearish zone).
- **Judas/Reversal freshness [I] S43:** the delivery FVG must be **unmitigated as of 09:25**.
- **Highest-TF preference [I] S52, S66:** when several same-direction FVGs overlap the tap, record the **highest** TF as `delivery_tf`.
- **Sponsored [I] S50, S53:** the delivery FVG lies inside a same-direction FVG of a higher TF. This waives the sweep requirement (1.6).
- **Alternate delivery `D-ALT` [I] S26, S29:** no qualifying FVG, but the manipulation swept an HTF external level (Asia/London H/L, PDH/PDL, ATH) or tapped the NWOG. Logged as a **separate cohort** (tests C1/H3).

### 1.6 Manipulation, protection, stop-side check
- **Manipulation leg [I]:** from the last opposite pivot before the open's first sweep to the sweep extreme `X*`.
- **Sweep requirement [I] S46, S50:** `X*` must take a pivot or marked level **while inside the delivery FVG**. Waived if sponsored, or if ES made the sweep while NQ held (*SMT as sweep substitute*, [S05, S19]).
- **Protected extreme [I] S59, S62:** `X*` qualifies when all of these hold: (a) it swept liquidity, (b) it happened inside the delivery FVG, (c) the sweep classified as a *sweep*, not a *run* (1.2).
- **Unprotected-stop flags [OP of I] S42, S44, S45, S67.** Between the stop and `stop ∓ 0.5R` (beyond the stop), check for any of: an unswept Asia/London/8 AM/PD level, a data H/L, an untapped EQL/EQH, an LRL cluster, or an **untapped same-direction FVG ≥15m**. Any flag → **skip**.
- **True vs false manipulation [I] S47.** The sweep must *take* the dominant liquidity on that side: the most extreme unswept level within `1.0 × ATR5` of the leg. If a larger unswept pool remains just beyond `X*`, the manipulation is **adding**, not taking → **skip** (wait for a re-manipulation).

### 1.7 ES "spot to distribute" [I] S54, S55
For a long (mirror for shorts), all three must hold:
1. In the same ±5-minute window, ES has tapped a **bullish FVG of any TF 5m–4h**, which need not match NQ's TF.
2. ES has **not inverted** that FVG (no body close below it).
3. ES has **no unprotected-stop flag** (1.6 checklist applied to ES) within `0.5 × (NQ stop distance × ATR5_ES / ATR5_NQ)` beyond ES's own manipulation low.

The **SMT** label is optional:
- `external` when the divergence occurs at a level from 1.3.
- `internal` otherwise.
- Any SMT before 09:40 is recorded but **does not count** toward the grade ("the open lies", [S62]).

### 1.8 Execution trigger (V-shape iFVG) [I] S43, S53, S66; thresholds [OP]
- **Trigger FVG:** an opposite-direction FVG formed *inside the manipulation leg* (bearish for a long).
- **Timeframe selection:**
  - **Default "highest-TF-in-leg"** [S30, S31]: scan 5m → 3m → 2m → 1m → 30s → 15s and pick the highest TF that has ≥1 qualifying FVG fully inside the leg. The trigger fires on a body close beyond the **distal edge of the first-formed FVG on that TF**. This inverts the whole collection (C5).
  - **Judas exception "fastest-valid"** [S53, S56]: use the lowest TF ≥30s that has a qualifying FVG. 15s only if 30s has none. The cohort is tagged.
- **V-shape:** inversion-close bar index − FVG completion bar index ≤ **6** bars on the trigger TF. Tag ≤3 as `V_tight`. ≥10 is an automatic skip [S25].
- **Displacement [OP of S53]:** inversion bar body/range ≥ 0.60, range ≥ 1.2 × MR_tf(20), and close beyond the distal edge. A close "right on the edge" fails [S25].
- **Entry:** market at the **close** of the inversion bar. Paper fill = close ± slippage (§6). **No limit orders. No front-running** in the strict cohort. Front-running is a separate cohort `FR` with its own preconditions (§4.5).
- **Never enter on the 09:30 1m bar** [S67, S69]. The earliest entry is the close of a bar ending ≥ 09:31:00.

---

## 2. Pre-market routine (09:15–09:29 ET) [I] S27, S49, S62

Fill one row of `pre-market-read.csv` **before 09:30**. Lock it (timestamp) and do not edit it after the open.

**Read 1: Context, "who's in control" (≈60 s)**
1. On 4h and 1h, list FVGs within 2 × ATR5 of price. For each one, mark: respected, inverted, or currently inside.
2. Assign `ctx_4h` and `ctx_1h` ∈ {bull, bear, neutral}: the side whose FVGs are being respected and not inverted [S49, S65].
3. Record any **condition**: "Bearish while inside 1h bearish FVG [a, b]; flips bullish on a 1h close above b."

**Read 2: Battlefield (≈60 s)**
4. Mark the unmitigated 15m/30m/1h/4h FVGs on both sides of price, plus 8 AM CR H/L, Asia/London H/L, PDH/PDL, data H/L, and NWOG (Monday).
5. Note any level that is **already protected** (swept inside an FVG) or **already taken**. These are not targets [S65].

**Read 3: DOL and LRL (≈60 s)**
6. Score draws above and below [OP of the "count the draws" rule, S62, S65]:

| Draw type (must be untapped) | Points |
|---|---|
| Triple EQH/EQL, or perfect EQH/EQL | 3 |
| Relative EQH/EQL | 2 |
| Untapped Asia/London H/L | 2 |
| Untapped 8 AM CR extreme | 2 |
| PDH/PDL | 2 |
| Data H/L | 2 |
| LRL cluster (≥3) | 2 (+1 if ≥5) |
| Untapped 1h/4h FVG | 2 |
| Untapped 15m/30m FVG | 1 |
| 9:30 wick (after 9:31) | 1 |
| NWOG (Monday) | 2 |
| **Protected / already taken level** | 0 |

7. `dol_side` = the side with the higher score. If |above − below| < 2, or if both sides have ≥5 points with price mid-range, set `dol_side = BOTH_WAIT` [S33, S49].

**Alignment (≈30 s)** [I] S41, S49, S65
8. `permitted` = directions not blocked by a containing opposite FVG (§3).
9. Verdict:
   - **LONG_ONLY / SHORT_ONLY**: `dol_side` ∈ permitted.
   - **WAIT_OTHER_SIDE**: context says one way but the DOL is the other way. Trade only after that opposite draw is taken and the structure rebuilds [S65].
   - **NO_TRADE**: e.g., the open already took the only DOL [S65], or a wedge.

**Scenarios (≈60 s)** [I] S49, S62
10. Write 2–3 lines of the form *IF [condition] THEN [model] TARGET [level] INVALID IF [event]*, plus "nothing by 10:10 (or 11:00) → no trade". For example:
    - S1 (A+): IF the open sweeps the 8 AM low into 1h bull FVG [a, b] THEN look for Judas long, target the LRL top / 8 AM high. INVALID IF a 1h close below a.
    - S2: IF the open sweeps into 15m bear FVG [c, d] THEN Judas short to the Asia low.
    - S3: IF a 15m close above d THEN look for continuation longs off a new 5m/15m FVG.

---

## 3. Direction permission (deterministic conditions) [I] S23, S33, S53, S57, S61, S63

Evaluate at the moment of the manipulation tap, and re-evaluate on every HTF candle close.

1. Let `B` = the set of bullish FVGs (15m–4h, plus daily if price is inside one) that currently contain price. Let `R` = the same for bearish FVGs.
2. If `B ≠ ∅` and `R = ∅` → **long permitted, short blocked** ("never short inside a bullish FVG") [S30, S41].
3. If `R ≠ ∅` and `B = ∅` → **short permitted, long blocked**.
4. If both are non-empty, let `tB` = the highest TF in `B` and `tR` = the highest TF in `R`.
   - `tB == tR` → **NO_TRADE** (wedge / ping-pong) [S33, S53].
   - `tR > tB` → shorts only, **if** the lower-TF bullish FVG is merely *defending* an LRL cluster below it (attack/defend [S57, S63]). Otherwise **NO_TRADE** (conflict [S53]).
   - `tB > tR` → mirror.
5. If both are empty, the direction is set by **which delivery FVG the manipulation taps** (§1.5), subject to the alignment verdict in §2.
6. **Condition flip:** a body close through a containing FVG on its own TF removes that FVG from `B`/`R`. If an HTF FVG flips, the inverted side becomes the "continuation" side for the rest of the day [S27, S49].
7. **Counter-HTF rebalance** (4h trend against the trade) is permitted only if steps 1–6 permit it, the stop is protected, and the target is LRL into an **untapped opposing FVG** [S62, S67]. Tag it `counter_htf=1`.

---

## 4. Setup models

Each model below lists its **mandatory checks**. A trade belongs to the **STRICT** cohort only if every mandatory check passes. Any trade taken with a failed check goes to the **DISC** (discretionary) cohort, and the failed checks are logged in `rule_deviations`. The hypotheses are evaluated on STRICT only.

### Universal mandatory checks (all models)
| ID | Check | Source |
|---|---|---|
| U1 | Entry time inside the model's window and ≤10:10 (EXT cohort: ≤11:00) | S55, S69 |
| U2 | Direction permitted by §3 | S30, S53 |
| U3 | Untapped HTF DOL in the trade direction exists and is ≥ 1R from entry | S41, S65 |
| U4 | **LRL ≥3** (§1.4) between entry and the DOL, or the DOL is itself LRL | S53, S66 |
| U5 | Target ladder contains **no protected/HRL level before 1R** | S45, S59 |
| U6 | Stop is **protected** (behind `X*` per §1.6). Exception: Continuation may use the pullback low swept inside a 5m/15m FVG | S59, S62 |
| U7 | **No unprotected-stop flag** on NQ (§1.6) | S44, S45 |
| U8 | ES spot to distribute (§1.7) | S54, S55 |
| U9 | Trigger = V-shape iFVG (§1.8): ≤6 bars, displacement, size OK, correct TF rule | S53, S66 |
| U10 | Stop distance ≤ `max_stop_pts` = min(40 pt, 1.5 × ATR5) [OP; S15 complains of 60-pt stops, S64 uses 30 pt] | S15, S64 |
| U11 | Daily limits not hit (§5.4) | S68, S69 |

### 4.1 M1: Judas swing (9:30 manipulation) [I] S43, S52, S56, S57, S61, S69
- **Window:** entries 09:31–09:45.
- **Pre-condition:**
  - *True accumulation* (A1): the 08:00–09:29 range generated LRL ≥3 on the side **opposite** the side the open will sweep (= the target side) [S56, S58].
  - The range should be an obvious box, not a trend: (high − low) of 08:00–09:29 ≤ 1.5 × ATR5 [OP].
- **Manipulation:** at or after 09:30 the open sweeps one side (8 AM CR / pre-market extreme / Asia-London level) **into an unmitigated delivery FVG ≥15m** [S36, S43, S44]. The sweep must be *taking* (§1.6).
- **Trigger:** V-shape iFVG, **fastest-valid** TF (30s floor, 15s exception) [S53, S56]. The strict cohort still requires the displacement test.
- **Stop:** beyond `X*` (§5.1).
- **Target:** 1R (primary). Log whether the LRL top / 8 AM opposite extreme / 9:30 wick was reached.
- **Cancel:**
  - No trigger by 09:45 → stop looking for M1 (the day can still produce M2/M3/M4).
  - The sweep becomes a *run* (new FVGs printing beyond `X*`).
  - ES makes a new extreme beyond its own sweep before the trigger fires.

### 4.2 M2: Failed Judas swing [I] S60, S65, S69
- **Window:** 09:31–09:50.
- **Pre-condition:** a **protected extreme already exists inside a 15m/1h FVG** in direction **d** (it can form pre-open, e.g., 09:26) [S60].
- **Trap:** the open moves against **d** and prints an apparent opposite Judas (an opposite V iFVG) whose target is that protected extreme (= HRL) → **do not take it** [S60, S65].
- **Requirement:**
  - Draw the fib from the open-move swing (the protected extreme side) to the opposite swing.
  - Price must **reach the 0.5** level of that leg and then **reclaim** it.
  - "If price does not reach 0.5, I will not take this trade" [S60].
- **Trigger:** V-shape iFVG in direction **d** after the 0.5 reclaim (30s allowed). SMT optional.
- **Target:** 1R. Log equal highs formed in the first minutes (BE magnet) and the 8 AM extreme.

### 4.3 M3: Textbook continuation [I] S09, S14, S31, S51, S69
- **Window:** 09:35–10:10. No first-5-minute entries [S37, S38].
- **Pre-condition:**
  - Displacement toward an untapped HTF DOL has created a **new 5m or 15m FVG** in the trend direction [S14, S28].
  - The DOL is still untapped.
  - No higher-TF opposite FVG (30m/1h/4h) is currently rejecting price [S51].
- **Pullback:** corrective, building **LRL ≥3 toward the DOL** (pullback highs for a long). An *aggressive* pullback (≤2 bars straight into the FVG with no pivots) → skip [S48, S51].
- **Location:**
  - Retrace into the new 5m/15m FVG.
  - The FVG lies at or below the **0.5** of the impulse leg (discount; 0.618–0.65 ideal) [S09, S60, S69].
  - A sweep inside the FVG = A+ (protected stop) [S51].
- **Trigger:** **highest-TF-in-leg** V-shape iFVG [S30].
- **Stop:** beyond the pullback extreme (protected if swept inside the FVG).
- **Stop-condition for the model:** after the DOL is taken, or once there are no new 5m/15m FVGs and price is failing levels, stop taking M3 in that direction [S14].

### 4.4 M4: Macro reversal / 10 AM reversal [I] S17, S21, S38
- **Window:** setup forms 09:50–10:10. Entry up to 10:15 is allowed if the FVG/SMT formed inside the window (tag `late_macro`) [S21].
- **Pre-condition:**
  - The 09:30 move extended **into an opposing unmitigated FVG ≥15m** or an untapped session/PD level [S21].
  - The opposite end of the 09:30 move (the 9:30 wick / 9:00 candle extreme) is untapped and is the DOL [S21].
- **Manipulation:** an internal liquidity sweep inside that FVG (or an ES-only sweep = SMT) [S21].
- **Trigger:** highest-TF-in-leg V-shape iFVG.
- **Cancel:** no setup by 10:10 → done (unless the EXT cohort is enabled) [S21].

### 4.5 Front-run variant (cohort `FR`, any model) [I] S64
Allowed only if all of these hold:
- The stop is **protected** (sweep inside an HTF FVG, preferably a re-manipulation).
- An **agreed-upon DOL** (untapped opposing 5m FVG) sits between entry and 1R, to serve as BE.
- A momentum candle closes beyond the trigger FVG's **proximal** edge on the next-lower TF.

Entry happens on that candle's close. The cohort is logged separately and never mixed into STRICT.

### 4.6 Excluded models
- *Pixie inversion* and paywalled *textbook reversal* internals are undisclosed [S63, S68].
- The 8:30 *data H/L* model conflicts with "no pre-market" [S66].
- The NWOG Sunday model is a separate strategy [S23].

The data H/L and NWOG levels are still used as **DOLs**.

---

## 5. Stops, targets, management, risk

### 5.1 Stop modes
| Mode | Rule | Use |
|---|---|---|
| **S1 protected (default)** | `X*` ∓ buffer, buffer = max(1.0 pt, 0.05 × ATR5) | Canon [S59, S62] |
| S2 momentum | Beyond the inversion candle's extreme ∓ 1 tick | Variant run [S53, S69] |

When an S1 stop would exceed U10's cap, switching to S2 is **not allowed** in the strict cohort (it would be a rule-fit). Skip the trade.

### 5.2 Targets
| Mode | Rule | Use |
|---|---|---|
| **T-1R (default)** | Fixed 1.0R, no partials, no runner | Matches backtest [S69], canon [S39, S68] |
| T-LRL | Target = top of the LRL cluster or the first DOL, if ≥1R, else skip | Variant run |

### 5.3 Break-even and exits
| Mode | Rule | Use |
|---|---|---|
| **BE-none (default)** | No BE move | Backtest protocol [S69] |
| BE-first-structure | Move to BE on a body close beyond the first internal structure level, **only if** that level is ≥0.5R from entry ("not too quick") | Variant [S59, S62] |
| ES-DOL exit (logged on all trades; enforced in variant) | If ES trades beyond its equivalent of the NQ target level before NQ reaches TP → exit at market | [S51] |
| Time stop | Flat at 11:00 | [S49, S62] |

Manual "stall" closes (S69) are **not allowed** in STRICT.

### 5.4 Daily limits [I] S68, S69
- **One win → done for the day.**
- **Max 2 losses → done.**
- A second trade after a loss or BE is allowed only if the original DOL is still untapped **and** a new full setup forms (a re-manipulation counts). BE does not count toward the loss limit. Max 3 attempts per day [OP].

### 5.5 Position sizing [I] S62
- **Formula:** `contracts_MNQ = floor( risk_$ / (2.00 × stop_pts) )`.
- **Paper default:** risk_$ = 0.5% of a notional $50,000 = $250 per trade [OP].
- If `contracts < 1` → skip (the stop is too wide for the risk unit).
- **Report everything in R.** Dollars are for realism only.

---

## 6. Paper-fill realism (pre-registered)
| Item | Default [OP] |
|---|---|
| Entry fill | Close of the trigger bar **+1 tick adverse**; **+2 ticks** if entry is before 09:35 |
| Stop fill | Stop price **+1 tick adverse**; **+2 ticks** before 09:35 |
| Target fill | Only if price trades **≥1 tick through** the target (touch ≠ fill) |
| Commission + fees | Set `cost_rt_per_contract` to your broker's actual MNQ round-turn. A placeholder is in the YAML; replace it before Phase 1 |
| Same-bar ambiguity | If stop and target are both inside one bar of the lowest TF available, assume **stop first** |

---

## 7. Grading (logged; not a filter beyond STRICT)
| Grade | Definition |
|---|---|
| **A++** | STRICT + external SMT (after 09:40) **or** sponsored delivery + in macro **or** 0.5/OTE location + LRL ≥5 |
| **A+** | STRICT (all U1–U11 + model checks) |
| **A** | One soft fail: LRL = 3 exactly but cluster loose; or ES check impossible (data gap); or V = 4–6 without V_tight |
| **B (pattern trade)** | Any hard fail: no delivery, no LRL, HRL target, unprotected stop, opposite PDA, V > 6 |

Only **A+/A++** count as STRICT. **A and B are never taken** in the strict run. They are logged as "shadow" signals with hypothetical outcomes, to measure what the filter removes (H2).

---

## 8. Universal NO-TRADE list (hard skips)
1. Long inside a bearish 15m–4h FVG / short inside a bullish one [S30, S41].
2. Same-TF opposite FVGs both containing price (wedge / ping-pong) [S33, S53].
3. Target is protected / HRL, or ES already took the target [S45, S47, S51].
4. Fewer than 3 LRL touches [S59, S66].
5. Unprotected stop: untapped level / EQL / LRL / same-direction ≥15m FVG within 0.5R beyond the stop [S44, S45, S67].
6. The manipulation **added** to liquidity instead of taking it [S47].
7. ES not in a spot to distribute [S54].
8. Inversion > 6 bars (≥10 = obvious skip), no displacement, tiny FVG [S25, S40, S53].
9. Entry on the 09:30 1m bar, or before 09:31 [S67, S69].
10. Pre-market entries [S66].
11. Aggressive pullback with no failure swings (falling knife) [S13, S48].
12. The HTF DOL was already reached today in this direction [S57, S65].
13. Low-volume chop with no FVGs printing [S40].
14. Daily limits hit [S68].

---

## 9. Test protocol

### Phase 0: Calibration (not scored)
- Mark 10 sessions from the instructor's own explicitly dated examples: S22 (Apr 20), S36 (May 26, Jun 2), S43 (Jul 15, his "no-trade" example), S62 (Jul 9, the course's signature trade), and S69 (Jul 20–24). Check that the definitions reproduce his reads.
- Record every disagreement in `calibration-notes.md`.
- **Do not tune parameters to match outcomes.** Only fix definitional bugs.

### Phase 1: Blind historical replay
- **Samples:**
  - **Replication sample** = Jul 20–Aug 31 2026 (his backtest window; compare results to S69).
  - **Out-of-sample** = Jan 2–Jun 30 2026 plus Sep 1–Oct 30 2026, all sessions, no cherry-picking.
- **Blindness:**
  - Use TradingView/FX Replay bar replay. Hide future bars.
  - Complete the pre-market row before stepping into the open.
  - Every decision (skip/take, with reasons) is written **before the next bar** (`decision_logged_before_next_bar = 1`).
  - Do **not** test dates you remember.
- **Minimum n for a verdict:** ≥ **50 STRICT trades** in out-of-sample. Expect roughly 2 setups/week, so about 120+ sessions.

### Phase 2: Forward paper (live, real time)
- 40 consecutive sessions, identical rules, executed live on paper or sim.
- The verdict needs Phase 2 to agree with Phase 1 within tolerance (below).

### Metrics (per cohort and per model)
- **Counts:** N, W, L, BE.
- **Win rates:** `WR_ex_BE = W/(W+L)` and `WR_all = W/N`.
- **Expectancy** `E_R = (ΣR_net)/N`, after §6 costs.
- **Rates:** BE rate, trades/week.
- **Risk:** max consecutive losses, max drawdown (R).
- **Excursion:** MAE/MFE distribution, time-to-1R.
- **Uncertainty:** Wilson 90% CI on `WR_ex_BE`. Bootstrap 90% CI on `E_R`.

### Break-even arithmetic at 1:1
With a cost of `c` R per trade and a BE fraction `b`, expectancy `E_R = w − l − c`, where w + l + b = 1. The required `W/(W+L) > 0.5 + c / (2(1 − b))`. For example, c = 0.05R and b = 0.25 → need **> 53.3%**.

### Pre-registered decision rules (STRICT, out-of-sample)
- **PASS:** `E_R ≥ +0.10R` **and** the lower 90% bound of `WR_ex_BE` > break-even WR **and** Phase-2 `E_R` within 0.15R of Phase-1.
- **FAIL:** `E_R ≤ 0` with N ≥ 50, **or** the upper 90% bound of `WR_ex_BE` < break-even WR.
- **INCONCLUSIVE:** anything else → extend the sample. Parameters stay unchanged.

### Hypotheses and ablations (each a separate pre-registered run)
| H | Test | Comparison |
|---|---|---|
| H1 | Core edge | STRICT E_R > 0 |
| H2 | The two-question ledger | STRICT vs shadow trades failing U4 and/or U6/U7 |
| H3 | Delivery type | FVG vs D-ALT vs none (shadow) |
| H4 | ES spot to distribute | U8 pass vs fail (shadow) |
| H5 | Time | 09:31–10:10 vs EXT 10:10–11:00 |
| H6 | Trigger TF rule | highest-TF-in-leg vs fastest-valid (all models) |
| H7 | Base rate | 8 AM CR double-break % (target ≥65%) from `pre-market-read.csv` |
| H8 | Management | BE-none vs BE-first-structure; T-1R vs T-LRL; S1 vs S2 |
| H9 | Front-running | FR cohort vs the same setups entered on close |
| H10 | LRL tier | 3 vs 4 vs 5+ touches |

**Multiple-comparison guard:** treat H2–H10 as exploratory. Only H1 is confirmatory.

---

## 10. Execution checklist (print this)

```
PRE-OPEN (lock by 09:29)
[ ] ctx_4h / ctx_1h + condition(s) written
[ ] battlefield: unmitigated 15m/30m/1h/4h FVGs, 8AM H/L, Asia/London H/L, PDH/PDL, data H/L, NWOG(Mon)
[ ] protected/taken levels crossed out
[ ] DOL score above __ / below __  -> dol_side ______
[ ] verdict: LONG_ONLY / SHORT_ONLY / WAIT_OTHER_SIDE / NO_TRADE
[ ] scenarios S1..S3 written with invalidation + "nothing by 10:10 = done"

AT THE SETUP (all must be YES for STRICT)
D  [ ] tapped unmitigated delivery FVG (15m+; 5m only M3) or sponsored   tf: ___
   [ ] direction permitted by §3 (not inside opposite FVG; not wedge)
T  [ ] untapped DOL >= 1R away                                         type: ___
   [ ] LRL >= 3 (untapped, rel. equal, clustered) toward DOL          count: ___
   [ ] nothing protected/HRL before 1R; ES hasn't taken the target
   [ ] stop PROTECTED (sweep inside delivery FVG) & NO unprotected flags (NQ)
   [ ] manipulation TOOK liquidity (not adding)
   [ ] ES in spot to distribute (in FVG, not inverted, no liquidity at its stop)
E  [ ] V-shape iFVG: <=6 bars, displacement, size OK, TF rule (highest / Judas-fastest)
   [ ] entry bar closes >= 09:31, <= 10:10 ; stop <= cap ; daily limits OK
EXEC: market at close | stop S1 | TP 1R | BE none | log ES-DOL event | flat 11:00
AFTER: 1 win = done | 2 losses = done | re-entry only with DOL intact + full new setup
```
