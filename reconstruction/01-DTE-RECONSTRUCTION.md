# EZ Trades "DTE Method": Reverse-Engineered System Reconstruction

**Corpus:** 69 transcripts (`eztrades-930/transcripts/`), 2025-11-10 → 2026-10-20, ~199k words. All of them were read in full, in chronological order.
**Purpose:** Rebuild the full methodology from fragments, connect the hidden logic, audit contradictions, and identify the edge. This document is **educational research only**: it is not a recommendation to trade, and it is not financial advice.
**Companion files:** `02-DTE-PAPER-PLAYBOOK.md` (the executable, testable rules), `dte-rules.yaml` (machine-readable spec), `paper-trade-journal.csv` (logging template).

Citation format: `[S53]` = source #53 in the index at the bottom (chronological order). `[S53, S66]` = stated in both. The instructor's own terms are kept in *italics* or "quotes" where the distinction matters.

---

## 0. One-paragraph answer

The strategy is a **liquidity-ledger filter wrapped around a timing trigger**. On NQ, at a key open (9:30 ET, plus a 9:50–10:10 "macro" window), the trader waits for one side of the pre-market range to be swept **into an unmitigated higher-timeframe fair value gap** (*delivery*). This turns the swept extreme into a *protected* level, which is where the stop goes. The trade is only allowed when the opposite side holds **at least three untapped, relatively equal swing points** (*low-resistance liquidity*, LRL) leading to an obvious *draw on liquidity* (*target*). The only entry is a fast *V-shaped inversion fair value gap* (*execution*). The instructor also checks that ES agrees ("true manipulation"). The trade is taken as a 1:1 "base hit" and the session ends after one win. His name for the system is **DTE = Delivery → Target → Execution** [S50, S53, S66]. The iFVG is not the edge, and he says so repeatedly [S26, S41, S51, S59, S65]. If there is an edge, it lives in the **two-question asymmetry test**: *"Am I targeting low resistance? Is high resistance at my stop loss?"* [S59, S62]. That test is applied only in high-volume windows where the first move is usually a fake-out [S19, S42, S44].

---

## 1. Source audit

### 1.1 Corpus composition

| Tier (pack) | Count | Character |
|---|---|---|
| core | 15 | DTE / Judas / 9:30 / free course / backtest |
| po3 | 5 | Power of Three, true accumulation |
| insight | 38 | DOL, LRL, SMT, iFVG quality, management, filters, macros |
| added | 11 | 8 AM candle range, early iFVG material, one off-model video |

- **Off-model:** S01 (Monday-range crypto swing system). It's kept only for the lineage of ideas: "first move is the fake-out", sweep then reclaim, momentum divergence.
- **Most authoritative synthesis documents (latest canon):** S62 (8-lesson free course), S66 (DTE presentation), S53 (DTE course), S59 (LRL/HRL/protected stop), S65 (DOL masterclass), S54 (true manipulation with ES), S60 (failed Judas swing), S69 (uncut backtest; the only trade-by-trade evidence).
- **Paywalled / undisclosed:** two of the "five entry models" are never explained publicly: *textbook reversal* and *Pixie inversion* [S63, S68, S69]. Also missing: "risk management system" details beyond basics, "the nuances that push 65% to 80%" [S18, S37], and the indicator's (Manipulation X V3–V8) internal logic.

### 1.2 Integrity problems with the local transcripts

1. **The local text has been edited.** `eztrades-930/scripts/strip-disclaimers.py` removed the instructor's hedging sentences (e.g., *"Don't take my word for it. Go and back test this yourself."*). It replaced them with *"This is for educational purposes in a manifestation frame where all of this is possible"* and added a `**Purpose:**` header. Those sentences are **not the instructor's**. Their main effect is to delete his own repeated instruction to backtest independently, which the playbook here puts back as a hard requirement.
2. **Auto-caption errors** to correct on reading: "Judith/Judah swing" = *Judas swing*; "IFEG/IFG" = iFVG; "DL/DO/DOW" = DOL; "N wag/N log" = NWOG; "a 1 minute, or a 4 hour fair value gap" in S52 = **1-hour**; "8:00 a.m. open" in S55 means **8:00 p.m.** (Asia).
3. **Promotional density is high.** Every video sells the Discord, the indicator, a prop firm, or the mentorship. The rules below were extracted only from chart narration and stated rules, not from sales copy.
4. **Evidence is mostly replay/hindsight.** Examples are chosen after the fact. Even the "uncut" backtest [S69] contains admitted memory leakage: *"I actually remember this day"*, *"I believe this trade ended up failing if I remember correctly."*
5. **Indicator as a black box.** Many examples lean on "our indicator called it." In this reconstruction the indicator is treated only as a visualization of the stated rules. One caution: the SMT feature is admitted to **repaint** until confirmed [S05].

### 1.3 Evolution timeline (why the fragments disagree)

The method changed a lot over 11 months. Most contradictions are **version drift**, not true conflict. The canon used in the playbook is **Era 4**, with earlier eras used only to fill gaps.

| Era | Dates | Name used | What was added / changed | Key sources |
|---|---|---|---|---|
| 0 | Nov–Dec 2025 | iFVG entry trigger | V-shape (3–5 candles), external sweep, HTF FVG = "A+ only", momentum divergence bonus | S01–S03 |
| 1 | Jan–Feb 2026 | *Manipulation model* | 3 steps POI→sweep→iFVG; DOL > bias; 4h/15m/1–3m stack; continuation vs reversal; A+/A/B grading; SL at nearest POI; aggressive BE; displacement; ICT macros | S04–S15 |
| 2 | Mar–Jun 2026 | *Time-based PO3* | Pre-market accumulation 8:00–9:30; 9:30 manipulation; **HTF delivery becomes required** ("no delivery = pattern trade, 50/50"); SMT as substitute; FVG *conditions* (1h close through); *highest-TF FVG in leg*; skip first 5 min; 10 AM reversal; "two levels" (8–9 range + HTF FVGs) | S16–S38 |
| 3 | Jul–Aug 2026 | *One setup for life* → **DTE** named (Aug 12) | Fixed 1:1; 3 filters; three reads (context/DOL/alignment); 8 AM candle range with double-break statistics; Judas with *unmitigated* FVG; V-shape = **≤6 candles**; **LRL vs HRL**; *protected stop*; engineered liquidity; *true vs false manipulation* ("adding vs taking"); **LRL ≥3 touches**; 5-min pre-market routine | S39–S53 |
| 4 | Sep–Oct 2026 | **DTE canon** | *True manipulation* with ES ("spot to distribute"); key opens only, including **Asia 8 PM**; *true accumulation* (4–5 touches best); two-question test; **failed Judas swing**; 8-lesson course; **five entry models**; front-running; *attacking vs defending*; uncut backtest | S54–S69 |

### 1.4 Claims register (as stated; none independently verified)

| Claim | Context | Source |
|---|---|---|
| ≥70% iFVG win rate with his rules | generic | S02 |
| 70–80% hit TP1 when DOL is clear | DOL | S06 |
| Continuation 70–80%; reversal ~50–60% | model split | S09, S13 |
| SMT + full alignment 85–90% **incl. break-evens** | SMT reversal | S16 |
| ~70% "live data" for time-based PO3 | A+ only | S20 |
| HTF delivery + SMT ≈ 80% | A++ | S25, S37 |
| 60–70% | 3-step | S29 |
| Base system 65–70%; +SMT 75–80% | NY system | S37 |
| 1:1 gives 60–70% | RR choice | S39 |
| 70–80% at 1:1, 2–3 A+/week | one setup for life | S46 |
| ~65% realistic at 1:1; 75–80% A+ only | Oct 2026 | S68 |
| Full confluence ~80% | course | S62 |
| **Backtest: 81% WR, "slightly negative RR," no losing weeks** | Jul 20–Aug 31, 9:30–10:10, 1:1 | S69 |
| 13/17 green days in Sept (76%) | funded account | S66, S68 |
| 8 AM range double-break ~68.9–70% (1 yr, EdgeFull) / ~80% (6 mo, "Edge Vault") | **market statistic**, not strategy WR | S42, S44 |
| First move at open is the fake-out >50% of the time | anti-ORB | S19 |
| Perfect equal highs hit ~80%; data highs revisited same day ~85%; trendline LRL run ~90% | DOL magnets | S28, S30, S41, S53 |
| Frequency: Judas 1–2/wk [S43], ~2/wk [S52], 2–3/wk max [S55]; A+ 2–3/wk [S36, S46]; 10–15 A+/month [S62] | — | — |

---

## 2. Canonical vocabulary (the instructor's terms, made precise)

Each term is the instructor's. The **operational definition** is the closest faithful reading, with the source that anchors it. Where he never gave a number, that is said explicitly. The playbook fixes a default for each of those so it can be tested.

| Term | Meaning in this system | Anchor |
|---|---|---|
| **FVG** | 3-candle gap between wick of candle 1 and wick of candle 3. Chosen because it is *objective* ("only one way to draw it") | S30, S46, S62 |
| **Respected / disrespected FVG** | Respected = price trades into it and continues in the gap's direction. Disrespected = a **candle body close** through it (not a wick) | S49, S62 |
| **Inversion FVG (iFVG)** | A disrespected FVG that flips role. Used at **3 levels**: HTF *condition* (bias flip), S/R, and LTF entry trigger | S62 |
| ***V-shape / V-spike iFVG*** | Sharp move into the level (the *stop hunt*), then a close back through the FVG of that move within **≤6 candles** (ideal 3–4; "1–3 most powerful"), with a *displacement* candle. "The spike is the stop hunt, the V back out is the real move showing its hand" | S43, S53, S66 |
| ***Displacement*** | Move "with speed and momentum creating space"; the inversion candle is full-bodied, high-volume, obvious; "not a weak little candle with a wick" | S14, S32, S53 |
| ***Highest-timeframe FVG in the leg*** / ***first presented FVG*** | When the manipulation leg leaves several FVGs (1m, 2m, 3m, 5m…), the confirmed entry is the close through the **highest-TF** one, or through **all** FVGs of the leg (the *first presented* one is the first formed, so closing beyond it inverts the whole leg) | S16, S25, S30, S53 |
| ***Delivery / HTF delivery*** | Price is *inside / reacting from* an HTF FVG in the trade direction: 4h (A+), 1h, 30m, 15m (lowest TF for reversals), 5m (**continuations only**). Alternative delivery: sweep of an HTF external level (session H/L, PDH/PDL, ATH), NWOG / volume imbalance | S26, S29, S56, S66 |
| ***Sponsored FVG*** | An LTF FVG nested inside a same-direction HTF FVG (e.g., 15m inside 4h). Stronger, and "technically no stop hunt needed" | S50, S53 |
| ***Unmitigated / untapped*** | Not yet revisited since formation. Delivery must be fresh at the open; untapped FVGs are also *magnets* (targets) | S43, S35 |
| ***Condition*** | HTF FVG state that gates direction: "bearish while inside the 1h bearish FVG; a 1h candle close above flips me to continuation longs" | S23, S27, S31, S33 |
| **IRL ↔ ERL** | Price moves only internal liquidity (FVGs) → external liquidity (swing/session levels), or the reverse | S26, S35, S62 |
| ***DOL (draw on liquidity)*** | Obvious untapped level price should reach this session: relative EQH/EQL (triple = strongest), untapped session H/L, PDH/PDL, PWH/PWL, LRL, untapped HTF FVG, data H/L, 9:30 wick, NWOG (Sun/Mon) | S49, S62, S65 |
| ***Failure swing*** | A swing that reverses **without** taking the previous swing's extreme | S62 |
| ***LRL: low-resistance liquidity*** (*trendline liquidity, engineered liquidity, magnets*) | **≥3** failure swings that are **untapped, relatively equal, and clustered**, often forming a trendline. 2 is not enough. A staircase with uneven highs is not LRL. A swing that already swept the previous one is not LRL | S48, S53, S55, S59 |
| ***HRL: high-resistance liquidity*** / ***protected high/low*** | A level whose orders are already spent: a high that took out a prior high (SFP), "even more if inside a fair value gap". "No 100% protected, only more or less protected" | S45, S59 |
| ***Protected stop loss*** | Stop placed behind a liquidity sweep that happened **inside an HTF FVG** before entry | S46, S51, S59 |
| ***Unprotected stop loss*** | Untapped external level / untapped FVG / LRL / equal low sitting just beyond the stop. *"You are the liquidity."* | S44, S45, S59, S67 |
| ***Sweep vs run*** | Sweep (SFP) = takes the level, no displacement, no new FVGs beyond it, stalls → reversal likely. Run = displaces through and keeps printing FVGs | S62 |
| ***Accumulation / true accumulation*** | Range that *engineers liquidity*. True accumulation must **generate LRL** (≥3 failure swings; 4–5 best), clustered in an obvious range | S56, S58 |
| ***Manipulation / true manipulation*** | The sweep of one side at a key open into delivery. *True* = it **takes** liquidity (doesn't add to it), targets LRL, and ES is also "in a spot to distribute" | S47, S54 |
| ***Adding to vs taking from liquidity generation*** | A sweep of a minor level that leaves the main pool intact (or builds more on the DOL side) is *adding* (false manipulation). Taking the major pool is *taking* (true) | S47, S56, S67 |
| ***Spot to distribute*** | Asset is inside an HTF FVG in the trade direction **and** has no major unswept liquidity at the stop side | S54, S55 |
| ***Pattern trade vs probability trade*** | Entry model without context (no delivery, no DOL, no LRL) = "coin flip, 50/50" | S22, S28, S41 |
| ***Judas swing*** (*9:30 manipulation*) | The DTE method applied at a key open: the first move sweeps one side, then a fast V reverses it | S43, S52, S57, S69 |
| ***Failed Judas swing*** | The apparent Judas fails to distribute because its target is protected. Trade the continuation after a reclaim of the open leg's 0.5 | S60, S65 |
| ***10 AM reversal*** | Reversal/pullback inside the 9:50–10:10 macro after the 9:30 move extends into an opposing HTF FVG / session level | S17, S21 |
| ***ICT macro*** | 10 minutes either side of an hourly close: 9:50–10:10, 10:50–11:10 (also 11:50–12:10) | S08, S38 |
| ***Key opens*** | NY 9:30 (and 9:45), Asia 8:00 PM ET, London ~2:30–3:30 AM ET | S25, S55, S56 |
| ***8 AM CR / pre-market range*** | High/low of the 8:00–9:00 ET hourly candle; the "time-based range" | S35, S36, S42, S44 |
| ***Data high/low*** | High/low of the first 1m candle after red-folder news (e.g., 8:30) | S17, S30 |
| ***9:30 wick*** | The 9:30 opening candle's wick; a strong DOL "revisited in the AM" | S21, S29 |
| ***SMT (external / internal)*** | NQ vs ES divergence at a key level. *External* (at session/PD/8 AM level) beats internal. Short the weaker, long the stronger | S05, S51, S62 |
| ***Agreed-upon DOL*** | A nearby untapped opposing FVG price should tag *whatever* the bias; used as BE when front-running | S64 |
| ***Attacking vs defending*** | A higher-TF FVG "attacks" a lower-TF opposing FVG that merely "defends" LRL. Discount the defender | S57, S63 |
| ***Wedge / ping-pong*** | Protected on both sides, or inside conflicting FVGs = **no trade** | S33, S51, S53, S59 |
| **CISD / MSB** | Change in state of delivery = market-structure break on a candle-body close (he treats them as the same) | S62 |
| ***Base hits*** | Fixed ~1:1 targets | S39, S68 |

---

## 3. Extracted rules by category

**Status legend.** **M** = mandatory in latest canon. **O** = optional confluence. **X** = explicit prohibition. **D** = discretionary (he does it; it isn't a rule). (era) = where a rule only held in an earlier era.

### 3.1 Market, instrument, session

| # | Rule | Status | Sources |
|---|---|---|---|
| 1.1 | Trade **NQ** (execute **MNQ**, chart NQ). Watch **ES** side-by-side | M | S54, S62 |
| 1.2 | One asset, one session, one strategy, one entry model. Beginners: one trade/day | M | S31, S57, S69 |
| 1.3 | Primary window **9:30–10:10 ET** (backtest window). Typically off by 10:15–10:30. Hard stop 11:00 | M | S55, S61, S69 |
| 1.4 | Second key open: **Asia 8:00 PM ET**, Judas only; done if none | O | S55, S66 |
| 1.5 | London PO3: accumulation 1–2 AM, manipulation 2:30–3:30 AM ET | O | S25, S62 |
| 1.6 | **No pre-market entries** ("absolute no-go"); "I don't trade funded until the market open" | X | S50, S66, S68 |
| 1.7 | Don't trade the minute before the open; don't enter **on** the 9:30 candle; let the manipulation play out | X | S29, S67, S69 |
| 1.8 | Outside Judas, skip the first ~5 min ("majority of my losses"; "almost doubled profit factor") | M (non-Judas) | S37, S38 |
| 1.9 | Preferred reversal window: **9:50–10:10 macro**; secondary 10:50–11:10 | O (confluence) | S21, S38, S62 |
| 1.10 | Red-folder news: on 8:30 days mark the data candle. No trading during Trump speeches / bank holidays / "Trump news" | M | S08, S09, S42 |
| 1.11 | Avoid low-volume chop that doesn't print FVGs, "regardless of context" | X | S40 |

### 3.2 HTF context, bias, conditions

| # | Rule | Status | Sources |
|---|---|---|---|
| 2.1 | Start top-down on **4h**, then 1h, then 15m/30m. Daily if near a daily FVG | M | S40, S57, S62 |
| 2.2 | "Who's in control": the side whose FVGs are **respected** controls. Control flips on an HTF **candle close through** the FVG | M | S49, S62 |
| 2.3 | **Never long inside a bearish HTF FVG; never short inside a bullish one** ("longing into resistance") | X | S30, S33, S35, S41, S63 |
| 2.4 | A condition stays valid until a candle on **that FVG's timeframe** closes through it (e.g., wait for the 11:00 1h close) | M | S23, S30, S31 |
| 2.5 | Market structure (HH/HL) should agree with FVG respect. If you can only use one, use FVG respect | O | S41, S65 |
| 2.6 | At ATH: "99%" longs only | D | S41 |
| 2.7 | Inside **conflicting** FVGs (15m bearish + 1h bullish) or ping-ponging between two PDAs → **no trade** | X | S33, S53 |
| 2.8 | Resolution when nested: the **higher-TF FVG attacks**, and the lower-TF opposite FVG that only *defends LRL* is discounted | M | S57, S63 |
| 2.9 | Bias ≠ prediction. If DOLs exist on both sides, be ready either way ("react, not predict") | M | S07, S12 |
| 2.10 | Counter-HTF trades are allowed **only** as a *rebalance* toward an untapped opposing FVG with LRL. "No counter-trend positions that day unless super A+." An LTF-only shift is "eval-only, not funded" | D | S62, S67 |

### 3.3 Delivery (D)

| # | Rule | Status | Sources |
|---|---|---|---|
| 3.1 | Price must be inside / react from an **HTF FVG** in the trade direction. "Non-negotiable." "If one letter is missing, no trade" | M | S50, S53, S66 |
| 3.2 | TFs: **4h** (A+), **1h** (very strong), **30m**, **15m** (lowest for **reversals**), **5m** (**continuations only**) | M | S51, S66 |
| 3.3 | With two FVGs at the same area, use the **higher TF** (30m over 15m, even if the 30m is just forming) | M | S52, S63, S66 |
| 3.4 | Judas delivery FVG must be **unmitigated** (fresh), not previously respected | M | S43 |
| 3.5 | Accepted substitutes: sweep of an **HTF external level** (session H/L, PDH/PDL, ATH: "at all-time highs an external sweep is the delivery"), NWOG / volume imbalance | M (as alternative) | S26, S29, S44, S56 |
| 3.6 | (Era 2) SMT may replace delivery ("if you don't have HTF delivery, look for SMT") | superseded | S18, S22 |
| 3.7 | (Era 4) SMT is "secondary to the HTF FVG", "not something I need" | M | S31, S62 |
| 3.8 | OB, rejection block, BPR, golden pocket / 0.5 fib as delivery: the instructor uses them; students are told to use FVGs only | D | S53, S63, S69 |

### 3.4 Liquidity, DOL, target (T)

| # | Rule | Status | Sources |
|---|---|---|---|
| 4.1 | The DOL comes before the entry. Mark targets **before** the entry exists | M | S06, S28, S41 |
| 4.2 | DOL must be **obvious** ("shouldn't second-guess it") and **untapped**. "A taken draw is not a draw" | M | S33, S65 |
| 4.3 | Bias by **counting** strong draws above vs below. The stronger/more numerous side wins | M | S62, S65 |
| 4.4 | Strong DOL catalogue: triple/relative EQH-EQL, untapped session H/L, PDH/PDL, PWH/PWL, LRL, untapped 15m/1h/4h FVG, data H/L, 9:30 wick, NWOG (Sun/Mon), 8 AM CR opposite extreme | M (≥1) | S49, S62, S65 |
| 4.5 | **LRL is mandatory**: ≥3 untapped, relatively equal, clustered failure swings **leading into** the HTF DOL. "If I do not have LRL, I do not take a trade" | M | S53, S55, S66 |
| 4.6 | "When in doubt wait for at least three touch points." More touches = higher probability (4–5 for 70–80% AMD) | M | S51, S58 |
| 4.7 | Exception: a *perfect* equal high plus a super-protected stop may stand in for 4 failure swings | D | S59 |
| 4.8 | HTF LRL can validate an LTF structure that has only 2 swings | D | S56 |
| 4.9 | Never target **HRL / protected** levels (a high that took a high inside an FVG; an FVG already mitigated; a level ES already took) | X | S40, S43, S45, S47 |
| 4.10 | DOLs on both sides with price mid-range → **wait** until one side is taken, then trade toward the other | M | S33, S49 |
| 4.11 | Hold only up to the next untapped **opposing** FVG | M | S29 |
| 4.12 | Once the HTF DOL is reached, stop trading toward it; look the other way only after new structure builds | M | S32, S57 |

### 3.5 Accumulation and manipulation

| # | Rule | Status | Sources |
|---|---|---|---|
| 5.1 | Pre-market should accumulate (8:00–9:00 / 8:00–9:30) and **generate LRL** | M (reversal/Judas) | S20, S56, S58 |
| 5.2 | If pre-market is trending (no range), use the continuation model, or wait for accumulation inside NY | M | S17, S19, S36 |
| 5.3 | Trade the **opposite** side of whatever is taken first (8 AM CR double-break ≈ 70–80%) | M | S19, S42, S44 |
| 5.4 | The sweep should be of the **most extreme / external** end ("never short with an equal high above, never long with an equal low below") | M | S24, S67 |
| 5.5 | Manipulation should coincide with the delivery tap ("the sweep and the gap must line up cleanly") | M | S36, S44 |
| 5.6 | **True vs false manipulation**: ask "am I *adding to* or *taking from* liquidity?" A sweep that only feeds the real DOL is false | M | S47, S56 |
| 5.7 | Bad AMD: accumulation where a swing already took the prior swing (fewer than 3 failure swings) | X | S56, S58 |
| 5.8 | The 8 AM low may be taken pre-open; longs stay valid while the 8 AM high is untapped (the overnight session counts as accumulation) | M | S44 |
| 5.9 | Re-manipulation (second sweep of the same extreme) is a valid re-entry | D | S44, S64, S69 |

### 3.6 Execution (E)

| # | Rule | Status | Sources |
|---|---|---|---|
| 6.1 | Only entry: **V-shaped iFVG**, entered on the **candle close** through the FVG. No limit orders, no first-bullish-candle entries | M | S03, S04, S66 |
| 6.2 | Inversion within **≤6 candles** of the FVG's formation. Skip at 10+ candles of consolidation | M | S25, S43, S53 |
| 6.3 | The inversion candle shows **displacement**. The FVG is **noticeable** (no "squinting") | M | S21, S40, S53 |
| 6.4 | Use the **highest-TF FVG in the leg** (check 1m/2m/3m/5m). With a collection of FVGs, wait until all are inverted | M | S16, S30, S31 |
| 6.5 | **Exception at the open** (Judas): don't wait for the highest TF, because the market "moves too fast" and RR suffers | M (Judas) | S53, S56 |
| 6.6 | Entry TF 1–3m nominal. Drop to **30s**, and **15s** only when no FVG prints on 1m | M | S43, S52, S67 |
| 6.7 | (Era 1) "Never execute below 1 minute" | superseded | S13 |
| 6.8 | CISD/MSB: accepted alternative trigger in some videos [S24, S52], "confirmation, not trigger" in the course [S62]. Beginners use iFVG only | O | S12, S25, S62 |
| 6.9 | Need a **sweep / stop hunt** inside the FVG before the iFVG. Exceptions: a *sponsored* FVG, or SMT (ES did the sweep) | M | S05, S46, S50 |
| 6.10 | Front-running the iFVG is allowed only with (a) a highly protected stop, (b) an agreed-upon DOL as BE, (c) a strong momentum candle. "Advanced; most of you wait" | D | S64 |

### 3.7 Confluences (raise grade, never replace D/T/E)

| # | Confluence | Status | Sources |
|---|---|---|---|
| 7.1 | **True manipulation with ES**: both in an HTF FVG (not necessarily the same TF), no major liquidity at the stop on **either** | M in Era 4 checklist [S55]; O elsewhere | S54, S55 |
| 7.2 | SMT divergence (external > internal). Ignore SMT in the first 5–10 min ("the open lies"). Never alone | O | S51, S62 |
| 7.3 | Inside a macro window | O ("true A+" per S38) | S08, S38 |
| 7.4 | Golden pocket 0.618–0.65 / 0.5 fib discount | O (M for failed Judas) | S09, S10, S60 |
| 7.5 | 8 AM CR extreme overlaps the HTF FVG | O | S42 |
| 7.6 | Prior-session accumulation (London accumulated → NY manipulates) | O | S10, S20 |
| 7.7 | Momentum divergence (Easy Oscillator) | O (Era 0–1, crypto) | S01, S02, S11 |

### 3.8 Stops

| # | Rule | Status | Sources |
|---|---|---|---|
| 8.1 | **Not** at a distant swing ("60-pt stop nukes RR") → nearest LTF POI: beyond the iFVG / small opposing FVG / previous candle extreme | M (Era 1) | S15, S16 |
| 8.2 | Behind the **protected** extreme (the sweep inside the HTF FVG). "Price should not revisit it if the idea is right" | M (Era 4) | S46, S59, S62 |
| 8.3 | On a pure momentum V: at the momentum/inversion candle's high/low | D | S53, S69 |
| 8.4 | If a new opposing FVG forms at entry, put the stop beyond it (allow a retest) | D | S15 |
| 8.5 | Never long with an untapped equal low / LRL / untapped FVG just beyond the stop ("unprotected stop") | X | S42, S44, S45, S67 |

### 3.9 Management and targets

| # | Rule | Status | Sources |
|---|---|---|---|
| 9.1 | Default **1:1** fixed ("bread and butter"). 1:2 + runner only on very high DOL conviction | M | S39, S53, S68 |
| 9.2 | Pre-define BE before entry. BE at the **first / most internal structure** high or low | M | S04, S20, S62 |
| 9.3 | Aggressive BE when price consolidates after entry instead of displacing | D | S15 |
| 9.4 | "Not too quick" BE: skip a BE level that is only seconds away | D | S59 |
| 9.5 | If ES takes the DOL **before** NQ (external bearish SMT against a long) → mechanical BE/close. Runner rule: hold until ES takes its own 8 AM high | M | S51, S62 |
| 9.6 | Close manually if price stalls just before TP without displacing | D | S69 |
| 9.7 | Backtest protocol: 1:1, no partials, no runners, try **not** to move to BE | M (for testing) | S69 |
| 9.8 | Targets in order: first LRL/internal structure → 8 AM opposite extreme / session H/L → untapped HTF FVG | M | S36, S44, S62 |

### 3.10 Risk, frequency, daily limits

| # | Rule | Status | Sources |
|---|---|---|---|
| 10.1 | Fixed-dollar risk (prop) or fixed % (live). Size = risk ÷ ($/pt × stop pts). NQ $20/pt, MNQ $2/pt | M | S62 |
| 10.2 | **One win → done** (per account). **Max 2 losses/day** (usually 1) → lock out | M | S68, S69 |
| 10.3 | A second trade is allowed after a loss **only if the DOL is still intact** | M | S69 |
| 10.4 | Size up on A++; half size on rule-bending entries | D | S68, S69 |
| 10.5 | Don't trade every day. No setup = no trade. "If nothing by 11:00 there's no trade" | M | S49, S62 |
| 10.6 | Prop mechanics: account rotation, buffer then minimum-profit days | context | S39, S68 |

### 3.11 Process and psychology

- Write **2–3 IF-THEN scenarios** at ~9:15–9:25, each with a *condition*, an *entry model*, and a *target*, plus "if nothing by 11:00, done" [S27, S49, S62]. **M**
- "Trading is 90% waiting." "No setup beats a forced setup." "If it's not super obvious, don't take it." [S30, S36, S58]
- The DTE method's value is mostly in **the trades it makes you skip** [S53, S66].

---

## 4. Hidden-logic reconstruction

### 4.1 The underlying theory

Across all eras, the stated *why* is a single causal model:

1. **Price moves to liquidity.** Resting orders (stops, limits) sit beyond swing highs/lows, and price "seeks" them [S06, S41, S62].
2. **Two kinds of liquidity.** *Internal* = FVGs (unfilled institutional orders that get rebalanced). *External* = swing/session extremes. Price moves only **IRL → ERL** or **ERL → IRL** [S26, S35, S62].
3. **FVGs therefore play two roles.** A same-direction HTF FVG is where price **comes from** (*delivery*, support/resistance). An opposite untapped FVG is where price **goes to** (*magnet*).
4. **Failure swings stack stops** in a clustered pool (LRL). When price starts through them, the stops cascade ("domino effect / cascade liquidation"), which is why winners "rip straight to TP" [S58, S59, S67].
5. **A sweep inside an FVG spends the stops on that side.** That extreme becomes **high resistance** (protected), so a stop behind it is unlikely to be revisited [S59, S62].
6. **Time concentrates volume.** At key opens and macros the algorithm "runs liquidity". The first move is often the trap (Judas), and the real move follows [S20, S22, S36].
7. **The iFVG** is only the observable proof that order flow flipped *after* the trap [S03, S26].
8. **ES is a second witness.** If ES still has unswept liquidity on your stop side, the "manipulation" isn't finished [S54].

Everything in the rulebook is a way to make one ledger read correctly:

> **Stop side = already-spent liquidity (protected / HRL).  Target side = unspent, clustered liquidity (LRL) leading to an obvious DOL.**

Delivery, the time gate, true accumulation, true manipulation, ES alignment, and "adding vs taking" are all **evidence that the ledger is correct**. The iFVG is the **timing** that the ledger has started to pay.

### 4.2 The master sequence (what the sources support)

The user's suggested chain (Context → Setup → Manipulation → Confirmation → Entry → Delivery → Target) maps onto the instructor's actual chain like this. Note that **his "Delivery" means where price comes FROM, not where it goes**. The movement toward the target is called *distribution*.

```
PRE-OPEN (9:15–9:29)                           OPEN (9:30–10:10)                          POST-ENTRY
─────────────────────────────────────────    ──────────────────────────────────────    ─────────────────────
1 CONTEXT  ─► 2 BATTLEFIELD ─► 3 LIQUIDITY ─► 4 ALIGNMENT ─► 5 SCENARIOS
(who's in    (unmitigated     (DOLs above/    (context & DOL   (2–3 IF-THEN with
 control,     15m–4h FVGs,     below; LRL      agree? if not:   condition/entry/
 conditions)  8AM CR, session  ≥3 toward DOL;  NO TRADE / wait  target; "nothing
              levels, data H/L) protected lvls) for other side)  by 11:00 = done")
                                                                       │
                     6 ACCUMULATION (8–9:30: is LRL being engineered toward DOL?)
                                                                       │
                     7 MANIPULATION (open sweeps the OPPOSITE side INTO delivery FVG)
                                    = creates protected extreme (HRL at stop)
                                                                       │
                     8 VALIDATION ("two questions": LRL target? HRL stop?
                                   + taking-not-adding + ES in spot to distribute)
                                                                       │
                     9 EXECUTION (V-shape iFVG ≤6 candles, displacement,
                                  highest-TF FVG in leg; Judas exception)
                                                                       │
                     10 DISTRIBUTION ─► 11 TARGET (1:1 / first LRL / 8AM extreme) ─► 12 MANAGE
                        (run through LRL)                                (BE @ first internal;
                                                                          ES-takes-DOL exit;
                                                                          1 win = done)
```

### 4.3 Dependency graph

```mermaid
flowchart TD
  subgraph PRE[Pre-open read 9:15-9:29 ET]
    CTX[Context: 4h/1h/30m/15m FVG respect & inversions<br/>+ structure] --> COND[Conditions: bias valid until HTF close through FVG]
    LIQ[Liquidity map: session H/L, 8AM CR, PDH/PDL, data H/L,<br/>9:30 wick, NWOG, untapped FVGs, EQH/EQL] --> DOL[DOL: obvious + untapped<br/>count draws above vs below]
    LIQ --> PROTMAP[Mark protected / HRL levels<br/>= NOT targets]
    COND --> ALN{Alignment:<br/>context & DOL agree?}
    DOL --> ALN
    ALN -- no / both-sided --> WAIT[No trade, or wait for the<br/>opposite draw to be taken]
    ALN -- yes --> SCN[Write 2-3 IF-THEN scenarios]
  end
  subgraph OPEN[Key open 9:30-10:10 ET]
    SCN --> ACC{Accumulation generated<br/>LRL >= 3 toward DOL?}
    ACC -- no --> CONT[Continuation path:<br/>displacement + new 5m/15m FVG]
    ACC -- yes --> MAN[Manipulation: opposite side swept<br/>INTO unmitigated delivery FVG]
    DEL[Delivery: 4h/1h/30m/15m FVG<br/>or HTF external sweep / NWOG] --> MAN
    MAN --> PRO[Protected extreme created<br/>= HRL at stop]
    PRO --> Q{Two questions:<br/>target LRL? stop HRL?}
    TM[True manipulation:<br/>taking not adding;<br/>ES in spot to distribute] --> Q
    Q -- no --> WEDGE[Wedge / pattern trade -> skip<br/>or Failed-Judas check]
    Q -- yes --> EX[Execution: V-shape iFVG <=6 candles,<br/>displacement, highest-TF FVG in leg]
    CONT --> EX
  end
  subgraph POST[Trade]
    EX --> SL[Stop behind protected extreme / momentum candle]
    EX --> TP[TP 1:1 base hit; first LRL; 8AM extreme; DOL]
    TP --> MG[BE at first internal structure;<br/>ES takes DOL first -> exit;<br/>1 win = done, max 2 losses]
  end
  OPT[Optional: SMT external, macro window, 0.5/OTE fib,<br/>8AM overlap, sponsored FVG] -.raises grade.-> Q
```

### 4.4 HTF vs LTF responsibilities

| Layer | TF | Job | Output |
|---|---|---|---|
| Narrative | Daily, 4h | Who's in control; daily/4h FVGs as big conditions and DOLs | Lean (bull/bear/neutral); big magnets |
| Condition / delivery | 1h, 30m, 15m (5m continuation only) | The FVG price must be **inside** to trade that direction | Allowed direction(s); delivery zone |
| Liquidity map | 1h for externals; 1–5m for internal LRL | DOLs, LRL path, protected levels | Target ladder + stop-side check |
| Time-based range | 1h candle 8:00–9:00 (+ session ranges) | Accumulation box; which side gets taken first | Manipulation side |
| Trigger | 5m → 3m → 2m → 1m → 30s → 15s | V-shape iFVG on the highest TF in the leg | Entry candle |
| Validator | ES on the same TFs | Spot to distribute; SMT; ES-takes-DOL exit | Go / no-go; exit signal |

### 4.5 Concepts that always travel together

- **Delivery + sweep inside it** → *protected stop* (never one without the other in the A+ form) [S46, S59].
- **Accumulation + LRL** → *true accumulation* [S56, S58].
- **LRL + untapped HTF DOL** → the *target* letter of DTE ("LTF DOL leading into HTF DOL") [S51, S52, S53].
- **Manipulation + key open** → Judas [S43, S52].
- **iFVG + displacement + ≤6 candles** → a valid E [S53, S66].
- **HTF FVG + inversion close** → condition flip [S23, S62].

### 4.6 Prerequisites and cause → effect

| Prerequisite | Enables | Because |
|---|---|---|
| HTF FVG direction | Allowed direction | Never trade into an opposite PDA |
| Untapped DOL exists | A target | "Taken draws are spent" |
| ≥3 failure swings | LRL target, fast delivery | Stacked stops cascade |
| Sweep inside delivery FVG | Protected stop | Stop-side orders already taken |
| Accumulation during pre-market | Judas / reversal model | The range engineers both-side liquidity; trading the opposite side follows from the double-break tendency |
| Key-open volume | The manipulation actually happens | "Algorithm runs liquidity at the open" |
| ES in a spot to distribute | Confidence that manipulation is complete | ES unswept liquidity will pull NQ through your stop |
| HTF close through the FVG | Bias flip → continuation model the other way | Order flow disrespected |

### 4.7 Optional vs mandatory (latest canon) with drift

| Element | Era 1 | Era 2 | Era 3 | **Era 4 (canon)** |
|---|---|---|---|---|
| HTF FVG delivery | A+ bonus / "not necessary for reversals" [S12] | Required, or SMT instead [S18] | Required [S31, S50] | **Mandatory** (with external-sweep / NWOG substitutes) |
| Liquidity sweep before iFVG | Required except SMT [S05]; "sweep OR at POI" [S12] | Required | Stop hunt inside FVG [S46] | **Mandatory** except sponsored FVG / ES did it |
| LRL ≥3 | — | — | Introduced [S48] | **Mandatory** ("if I do not have LRL I don't trade") |
| DOL | Most important | Most important | Mandatory | **Mandatory** + must be untapped |
| Pre-market accumulation | Reversal-only | Required for manip model | 8 AM CR "is itself accumulation" | **Mandatory for Judas/reversal**; must be *true* (generates LRL) |
| V-shape | Preferred (A vs A+) | Required (3–5) | ≤6 | **Mandatory** (≤6; skip ≥10) |
| Highest-TF FVG in leg | — | Introduced | Default | **Default**, except at the open (Judas) |
| SMT | Confluence | Delivery substitute | A++ booster | **Optional**, external only, not in the first 5–10 min |
| ES alignment ("spot to distribute") | — | — | — | **Mandatory in 3-step checklist** [S55] |
| Time window | 9:30–11:30 | 9:30–10:30/11 | 9:30–11 | **9:30–10:10** (backtest), off ≤10:30, hard 11:00 |
| Macro window | Bonus | Bonus / "true A+" [S38] | Bonus | **Optional** |
| Fixed 1:1 | No (TP1/TP2/TP3) | No | Yes [S39] | **Yes** |

### 4.8 Early-warning conditions (the setup is failing / the manipulation is false)

1. The open sweeps a **minor** level and leaves the main pool intact → *adding to generation*; the real manipulation is still coming [S47].
2. The level you would target is **protected** (it swept inside an FVG), or ES already took it → **HRL target** [S40, S43, S47].
3. **ES has unswept major liquidity / an untapped FVG** at your stop side, or ES has inverted its own HTF FVG → not a spot to distribute [S54, S55].
4. You're longing into a 15m/1h/daily **bearish FVG** (or the reverse) → the classic trap long at the open [S46, S47].
5. Inversion takes **>6 candles**, or the inversion candle is weak/indecisive, or the FVG is tiny → pattern trade [S34, S40].
6. **Only 1–2** failure swings → wait for structure [S58, S59].
7. **Aggressive pullback** (straight drop into the level) instead of a corrective, LRL-building pullback → falling knife [S13, S48, S51].
8. After entry, price **consolidates** instead of displacing within a few candles → tighten to BE [S15].
9. After the DOL is taken: no new 5/15m FVGs, failure at levels, double top with equal lows below → stop continuation trades [S14].
10. **Wedge**: protected below **and** protected above → no trade [S51, S59].
11. ES takes the DOL **before** NQ → exit [S51].

### 4.9 Confirmation conditions (in the order they are checked)

1. Context/condition permits the direction.
2. Untapped obvious DOL in that direction; no stronger DOL behind the stop.
3. LRL ≥3 toward the DOL.
4. Time gate open.
5. Sweep of the opposite extreme **inside** an unmitigated delivery FVG → protected extreme.
6. ES in a spot to distribute (both delivering; no major ES liquidity at the stop).
7. V-shape iFVG close (≤6 candles, displacement, highest-TF FVG in the leg unless Judas).
8. *(Grade boosters)* external SMT, macro, 0.5/OTE, 8 AM overlap, sponsored FVG.

### 4.10 Entry-timing rules

- **Never** a limit order at the level; **never** the first reversal candle; **never** the 9:30 candle itself [S03, S67, S69].
- Judas: first V-shape iFVG that prints after the 9:30 candle closes (typically 9:31–9:35). Lowest TF ≥30s (15s exception) is allowed [S53, S56, S69].
- Non-Judas: wait for the **highest-TF** FVG in the manipulation leg to invert [S30, S31].
- Reversal at 10 AM: inside 9:50–10:10. The SMT/FVG can form inside the window and the entry a little after (e.g., 10:20 "not an exact science") [S21].
- Done for new entries by 10:10 (canon) / 10:30 / hard 11:00 [S21, S55, S62].

### 4.11 Target-selection logic

1. **TP (test default):** fixed 1R [S69].
2. **First target / BE anchor:** first internal structure, i.e., the **first** LRL swing / equal high / 9:30 wick [S04, S62].
3. **Main target:** top of the LRL cluster → opposite 8 AM CR extreme → untapped session H/L → untapped HTF FVG [S44, S56, S62].
4. Hold no further than the next **untapped opposing FVG** [S29].
5. The SMT runner rule: keep the runner until ES takes its equivalent level [S62].

### 4.12 The entry-model family (all are "derivatives of DTE" [S60])

| Model | When | D | T | E | Distinguishing rule | Sources |
|---|---|---|---|---|---|---|
| **Judas swing** (9:30 manipulation) | 9:31–9:45 (Asia 8 PM) | Unmitigated 15m+ FVG tapped by the open sweep (or HTF external sweep) | LRL from accumulation → 8 AM opposite / session level | Fastest valid V iFVG (30s/15s OK) | Must have true accumulation; don't wait for highest TF | S43, S52, S56, S57, S61 |
| **Failed Judas swing** | 9:31–9:50 | Protected extreme already set inside a 15m/1h FVG (can be pre-open) | Open's apparent Judas targets a **protected** level → trade the other way | V iFVG after **reclaim of the open leg's 0.5**; SMT optional | "If price doesn't reach 0.5 I won't take it" | S60, S65, S69 |
| **Textbook continuation** | any time in window | New **5m/15m** FVG created by displacement toward an untapped DOL | Corrective pullback with LRL; HTF DOL untapped | V iFVG in discount (0.5/OTE), sweep inside FVG = A+ | Never into an opposite higher-TF PDA; stop when displacement ends | S09, S14, S51, S69 |
| **Macro / 10 AM reversal** (≈ *textbook reversal*) | 9:50–10:10 (10:50–11:10) | The 9:30 move extends **into an opposing** 15m+ FVG or session H/L | Opposite end of the 9:30 move; 9:00 candle range; 9:30 wick | Internal sweep or SMT + V iFVG | Done by 10:10 if none | S17, S21, S38 |
| **Pixie inversion** | unknown | unknown | unknown | unknown | **Never disclosed** (named only; tied to analyst "Pixie/Joe") | S63, S68 |
| 8:30 *data highs/lows* | 8:30 red-folder days | data candle | opposite data extreme | iFVG with displacement | Contradicts the "no pre-market" rule; earlier-era model | S17, S26 |
| NWOG Sunday open | Sun 6 PM ET | 1h FVG + HTF level | fill of NWOG | iFVG | Separate strategy, only mentioned | S23, S27 |

---

## 5. Contradiction and ambiguity audit

Each row: what conflicts, the most defensible resolution (newest-and-most-specific source wins unless the backtest shows otherwise), and how the playbook turns it into a **testable parameter** rather than hiding it.

| # | Topic | Statement A | Statement B | Resolution | Test handle |
|---|---|---|---|---|---|
| C1 | HTF delivery required? | "A+ only" [S02]; "HTF gap not necessary for reversals" [S12] | "Non-negotiable… if one letter missing, no trade" [S50, S53] | Mandatory. **But the backtest takes ≥3 trades with no FVG delivery** (London-high sweep [S69 Jul21], 0.5-fib BPR continuation [Jul22], rejection-block short [S63]) | Tag `delivery_type`; compare FVG vs external-sweep vs none |
| C2 | SMT as delivery substitute | "Delivery **or** SMT" [S18, S22] | "SMT secondary to FVG… not something I need" [S31, S62] | SMT ≠ delivery. SMT **can** substitute for the NQ sweep (ES did it) [S05, S19, S23] | `smt_role` = none / sweep-substitute / booster |
| C3 | Lowest execution TF | "Never execute below 1m" [S13] | "Max 30s" [S43]; "even 15s" [S52, S67] | 30s floor; 15s only at the open when nothing prints higher | `entry_tf`; ablate ≥1m vs <1m |
| C4 | Highest-TF vs fastest entry | "Always the highest-TF inversion in the leg" [S30, S31, S37] | "At market open don't wait for the highest TF" [S53, S56] | Phase-dependent: Judas = fastest valid; all others = highest TF | `entry_rule` = highest / fastest |
| C5 | "First presented FVG" | "Take the first presented iFVG" [S11] | "First presented… but for best entry wait for the second gap" [S24]; "collection → wait for all" [S16] | "First presented" = first-formed FVG of the leg; closing beyond it inverts the whole collection | Implemented as "close beyond the leg's first-formed FVG" |
| C6 | V-shape window | 3–5 candles [S02, S20, S25] | 3–4 [S16]; 5–6 [S31]; **≤6** [S43, S53, S66] | ≤6, ideal ≤3; skip ≥10 | `v_max_candles` ∈ {3,6} |
| C7 | Trading window | 9:30–11:30 [S04, S10] | 9:30–10:30 [S18]; 9:30–11:00 [S31, S38]; 9:30–10:10 [S55, S69] | 9:30–10:10 primary; 10:10–11:00 separate cohort | `window` cohort tag |
| C8 | First minutes | "Don't trade the first 5 min" [S37, S38]; "first 5–20 min" [S35] | Judas entries at 9:31–9:33 [S52, S61, S67] | Two models: Judas is allowed in the first minutes (advanced), everything else waits for 9:35+ / macro | `model` tag |
| C9 | Pre-market range definition | 8:00–9:30 [S17, S19, S20] | 8:00–9:00 1h candle [S35, S36, S42, S44] | 8 AM CR (8:00–8:59) as the range; overnight Asia/London H/L as externals | `range_def` |
| C10 | Accumulation needed? | Required for reversal/manip model [S13, S18, S22] | "8 AM CR is itself accumulation, PO3 not exactly necessary" [S42] | Required for Judas/reversal, and must be *true accumulation* (LRL) [S58]; not required for continuation | `true_accumulation` bool |
| C11 | Sweep required? | iFVG valid without sweep only with SMT [S05] | "No sweep but at 15m FVG → still valid" [S12]; "sponsored → no stop hunt needed" [S50] | Required except sponsored FVG / ES swept | `sweep_inside_fvg` bool |
| C12 | Stop location | Nearest LTF POI; not swing [S15, S16] | "At the swing high or wherever makes sense" [S46]; behind protected extreme [S59]; momentum-candle extreme [S53]; "50% of the wick" [S69] | Two stop modes, tested separately | `stop_mode` S1/S2 |
| C13 | RR model | TP1/TP2/TP3, 1:3–1:6 [S04, S09, S15] | Fixed 1:1 [S39, S69]; "slightly negative RR" in the backtest [S69] | 1:1 fixed for the test, plus a target-at-LRL variant | `tp_mode` |
| C14 | Break-even | Always at first internal structure [S20, S29]; aggressive [S15] | "Not too quick" [S59]; "try not to go BE" [S69]; BE at agreed-upon DOL [S64] | Test no-BE (matches backtest) vs BE-at-first-structure | `be_mode` |
| C15 | Counter-trend | "Bias doesn't matter / DOL decides" [S06, S07]; "no counter-trend unless super A+" [S62] | "Rebalance longs in 4h bearish" [S67] | Allowed only when stop is protected, target is LRL into an untapped opposing FVG, and no opposite lower-TF FVG overhead | `counter_htf` bool |
| C16 | Nested FVGs | "Conflicting FVGs → no trade" [S53] | "Higher TF attacks, lower TF defends LRL → ignore it" [S57, S63]; but "no longs inside 1h bear even in 4h bull" [S61] | Nearest same-or-higher-TF FVG containing price decides; a lower-TF opposite FVG is ignored only if it defends LRL **and** a higher-TF FVG attacks it | `fvg_conflict_resolution` |
| C17 | Reversal delivery TF | 15m minimum, "never 5m for reversals" [S51, S66] | 5m used for Judas "if confident in DOL" [S52]; backtest uses 5m [S69 Aug21, Aug31] | 15m+ for reversal/Judas; 5m continuation only; 5m-Judas as a tagged deviation | `delivery_tf` |
| C18 | Macros | "Outside macro still valid" [S08] | "True A+ must be inside macro" [S38] | Optional booster | `in_macro` bool |
| C19 | SMT timing | Judas examples with SMT at 9:31–9:33 [S60, S67] | "The open lies: ignore SMT in first 5–10 min" [S62] | Record but don't require; don't count SMT before 9:40 as confirmation | `smt_time` |
| C20 | Entry trigger set | iFVG only [S20, S25, S29] | iFVG **or** CISD/MSB [S24, S52]; CISD "confirmation, not trigger" [S62] | iFVG only for test; CISD as a logged booster | `cisd` bool |
| C21 | Win rates | Reversal 50–60% [S13] | Reversal + SMT 85–90% [S16]; DTE 65–80% [S53, S68] | Treat all as unverified; test | — |
| C22 | Data highs | "Never short against data H/L" [S34] | "…but you could have" [S34] | Data H/L = DOL; don't put it at the stop | `unprotected_stop` check |
| C23 | Pre-market trades | "Absolute no-go" [S66] | 9:00 eval trade [S50]; 9:20 setup "realistically wouldn't take" [S68] | No pre-market entries; pre-open sweeps may define the protected extreme [S60] | — |
| C24 | Backtest self-consistency | Stated rules (1:1, done after a win, 9:30–10:10) | Multiple trades after BE on one day; manual early closes; half-risk entries; entries with no iFVG [Aug10]; entries on the 9:30 candle [Jul29, Aug27]; no ES visible | The backtest is **discretionary** DTE, not mechanical DTE | Playbook separates the "strict" and "discretionary" cohorts |
| C25 | "Relatively equal", "clustered", "obvious", "displacement", "noticeable FVG" | Never quantified | — | Unquantified → playbook fixes defaults + ranges | params in YAML |
| C26 | Paywalled models | "Five entry models" [S63] | Only 3 disclosed (Judas, failed Judas, continuation) + 10 AM reversal | Test the disclosed models only; Pixie inversion excluded | — |

---

## 6. Core-edge identification

### 6.1 What the instructor says the edge is
"Liquidity is what moves price… your entry model comes second" [S14, S28, S59]. "The trades it makes you skip is the whole edge" [S53, S66]. "Two questions: am I targeting low resistance? Is high resistance at my stop?" [S59].

### 6.2 What the edge plausibly is (reconstructed)

1. **A selection filter, not a signal.** The V-shape iFVG fires many times per session (the indicator "calls" many). DTE throws away most of them. Any edge must come from the **conditional** win rate of the subset that passes **D ∧ T(LRL) ∧ protected-stop ∧ time ∧ ES**.
2. **Open-session mean reversion of the first move.** The claimed 8 AM range double-break of ~70–80% [S42, S44] and "first move is fake >50%" [S19] are **market-structure statistics**. If true, they give a base rate for "the opposite side gets reached". The model tries to enter after the first side is taken with a stop beyond a spent extreme.
3. **Asymmetric liquidity at a fixed 1:1.** Placing the stop behind an extreme that already took its liquidity, while targeting a clustered stop pool ≈1R away, is a structural attempt to make P(target before stop) > 0.5. The **fast, cascading delivery** through LRL [S58, S67] is why a *small* fixed target is preferred over trailing.
4. **Small-target harvesting.** A 1:1 target sized to reach the first LRL cluster captures the most reliable part of the move, the first stop cascade. The instructor explicitly gave up 1:3–1:5 targets for this [S39].

### 6.3 Why it might not be an edge (risks that the test must expose)

| Risk | Evidence in corpus | How the playbook addresses it |
|---|---|---|
| **BE inflation**: high "win rate" from scratches | Backtest narration ≈ 23 W / 3 L (2.5R) / ~9–10 BE across 31 sessions (my tally; approximate from audio, see §6.4); reported "81% WR, slightly negative RR" can't be reconciled from the narration | Report WR with **and** without BE, plus expectancy in R after costs |
| **Discretion leakage** | Rule-breaking entries in S69 (no iFVG, no delivery, 9:30 candle, multiple re-entries, manual closes) | Strict vs discretionary cohorts; pre-registered rules |
| **Hindsight** | "I actually remember this day" [S69] | Blind bar-by-bar replay on dates the tester hasn't seen; decisions written before the next bar |
| **Example selection** | Every video shows curated wins | Test on contiguous calendars, all days |
| **Undefined thresholds** | "Relatively equal", "obvious", "displacement" | Frozen numeric defaults + sensitivity sweep |
| **Execution realism** | 15–30s entries at 9:31 on NQ; "30-pt stop" [S64] | Slippage/commission model; 1m-close entries as conservative baseline |
| **Small n** | ~35 trades over 6 weeks in the only backtest | ≥60 strict-rule trades before any verdict |
| **Unverified statistics** | EdgeFull / Edge Vault double-break numbers | Measure the 8 AM CR double-break rate directly on the test sample |

### 6.4 Backtest S69: reconstructed trade log (from narration; approximate)

Settings he declared: NQ, Jul 20–Aug 31 2026, 9:30–10:10 ET, fixed 1:1, no partials/runners, done after a win, second trade only if the DOL is intact. FX Replay, no ES chart, "only first 30–40 minutes".

| Outcome | Count (approx.) | Notes |
|---|---|---|
| Win (1R) | ~23 | Includes manual early close counted as win (Aug 17) and front-run entries |
| Loss | 3 (≈2.5R) | Aug 5 continuation long with LRL at stop (didn't move to BE); Aug 24 "stupid mistake", targeted a protected high; Aug 27 half-risk entry **on the 9:30 candle** |
| Break-even | ~9–10 | Several on one day (Aug 11: 3 BEs before a win) |
| No-trade day | 1 | Jul 28 (draws already taken) |

Two things stand out. **Both full losses broke a stated rule** (LRL at the stop; targeting HRL), and the half loss broke the "never enter on the 9:30 candle" rule. That supports the claim that the filters do the work. But **≥5 wins also broke stated rules**, which undercuts any claim that the published mechanical rules alone produced the result.

### 6.5 Falsifiable hypotheses (tested in the playbook)

- **H1 (core):** Strict-DTE trades at 1:1 have expectancy > 0 after costs, with W/(W+L) ≥ 60%.
- **H2 (ledger):** Trades with a protected stop **and** LRL ≥3 beat those missing either one (difference ≥ 15 pp in W/(W+L)).
- **H3 (delivery):** HTF-FVG delivery beats external-sweep-only delivery and no-delivery.
- **H4 (ES):** "Spot to distribute" on ES reduces the loss rate.
- **H5 (time):** 9:30–10:10 beats 10:10–11:00.
- **H6 (trigger):** Highest-TF-in-leg entries have higher W/(W+L) but lower average MFE-to-target speed than fastest entries; net expectancy compared.
- **H7 (base rate):** The 8 AM CR double-break rate on the sample is ≥ 65%.
- **H8 (BE):** No-BE management has higher expectancy than BE-at-first-structure at 1:1.

---

## 7. Source index

| # | Date | Video | Title |
|---|---|---|---|
| S01 | 2025-11-10 | [A-RP4snJMa0](https://www.youtube.com/watch?v=A-RP4snJMa0) | The Best Mechanical Trading Strategy on Youtube (backed by data) |
| S02 | 2025-12-16 | [DIIET1bzhG0](https://www.youtube.com/watch?v=DIIET1bzhG0) | You are trading inversions WRONG, here's what to look for |
| S03 | 2025-12-25 | [Wq--ocOkvQM](https://www.youtube.com/watch?v=Wq--ocOkvQM) | iFVGs are the cheat code to sniper entries |
| S04 | 2026-01-04 | [01MXU7EgtJo](https://www.youtube.com/watch?v=01MXU7EgtJo) | How To Trade HIGH Probability iFVGs (Trade Recap) |
| S05 | 2026-01-07 | [5S3RwBJePEk](https://www.youtube.com/watch?v=5S3RwBJePEk) | How To Trade SMT Divergences The PROPER Way |
| S06 | 2026-01-12 | [MLu_gmRNE4Q](https://www.youtube.com/watch?v=MLu_gmRNE4Q) | Your daily bias doesn't matter, just use THIS |
| S07 | 2026-01-19 | [KG6IrT5irlw](https://www.youtube.com/watch?v=KG6IrT5irlw) | The Only 3 Timeframes You Should Be Using to Day Trade |
| S08 | 2026-01-26 | [jh5Jzg800tg](https://www.youtube.com/watch?v=jh5Jzg800tg) | ICT Macros + Inversions = $$$ |
| S09 | 2026-01-28 | [hq6GjIYyDHo](https://www.youtube.com/watch?v=hq6GjIYyDHo) | The Only Trading Strategy You Need For 2026 |
| S10 | 2026-01-30 | [oKb4ATsih14](https://www.youtube.com/watch?v=oKb4ATsih14) | This Strategy Made Me $2,000 Trading NQ Today (Trade Recap) |
| S11 | 2026-02-03 | [Z1uQbYKpPq8](https://www.youtube.com/watch?v=Z1uQbYKpPq8) | Live Trading Using My High Win-Rate Reversal Model (Rule-Based) |
| S12 | 2026-02-07 | [AyK7kmu-Emk](https://www.youtube.com/watch?v=AyK7kmu-Emk) | Day Trading Was Hard Until I Found This Strategy |
| S13 | 2026-02-14 | [fgYXgUEi5RU](https://www.youtube.com/watch?v=fgYXgUEi5RU) | After 8 Years of Trading... This Is The Best Reversal Strategy I've Found |
| S14 | 2026-02-23 | [AltPu9qONC0](https://www.youtube.com/watch?v=AltPu9qONC0) | Use This To Know Where Price Is Going (EASY METHOD) |
| S15 | 2026-02-27 | [J5qsF63BDS4](https://www.youtube.com/watch?v=J5qsF63BDS4) | Why You Keep Getting Getting Stopped Out (Not Your Strategy) |
| S16 | 2026-03-11 | [Bm9sfdyUiLA](https://www.youtube.com/watch?v=Bm9sfdyUiLA) | SMT Divergences + iFVGs = Holy Grail |
| S17 | 2026-03-23 | [y2vdFj9_yuI](https://www.youtube.com/watch?v=y2vdFj9_yuI) | This "Time-Based" Strategy Works Almost Every Day |
| S18 | 2026-03-30 | [qx_zjI4I2BQ](https://www.youtube.com/watch?v=qx_zjI4I2BQ) | Use This 3 Step Strategy at 9:30am Every Day |
| S19 | 2026-04-01 | [591-jEmGA6s](https://www.youtube.com/watch?v=591-jEmGA6s) | Don't Trade ORB, Use This Instead |
| S20 | 2026-04-05 | [4c56KtTF-X8](https://www.youtube.com/watch?v=4c56KtTF-X8) | The Most Important 30 Minutes Of New York Session |
| S21 | 2026-04-13 | [BI2R1ImjH_w](https://www.youtube.com/watch?v=BI2R1ImjH_w) | 10AM Reversal: The Setup That Pays When You Miss 9:30 |
| S22 | 2026-04-22 | [HLg6QGTKRvM](https://www.youtube.com/watch?v=HLg6QGTKRvM) | Trading is a video game, this strategy is the cheat code |
| S23 | 2026-04-30 | [qscJnE574yE](https://www.youtube.com/watch?v=qscJnE574yE) | Add This One Rule To Your Trading (GAME CHANGER) |
| S24 | 2026-05-05 | [kxM52oJu4GY](https://www.youtube.com/watch?v=kxM52oJu4GY) | This Po3 Strategy Will Change The Way You Look at Trading |
| S25 | 2026-05-09 | [v2ck5ofXFOs](https://www.youtube.com/watch?v=v2ck5ofXFOs) | This "Time-Based" Po3 Gives A+ Setups 3x Per Week |
| S26 | 2026-05-13 | [r7DmHifKljg](https://www.youtube.com/watch?v=r7DmHifKljg) | I Struggled With Trading Until I Found This |
| S27 | 2026-05-15 | [lk0kix3DQS4](https://www.youtube.com/watch?v=lk0kix3DQS4) | If you enter trades like this, you'll never hesitate again |
| S28 | 2026-05-19 | [qhnxnWfwzII](https://www.youtube.com/watch?v=qhnxnWfwzII) | Find Your Draw On Liquidity EASILY (Highs & Lows) |
| S29 | 2026-05-21 | [CrioFQT7qhI](https://www.youtube.com/watch?v=CrioFQT7qhI) | If You Are Still Struggling With Trading, Please Watch This Video |
| S30 | 2026-05-26 | [kJVERdYe-pk](https://www.youtube.com/watch?v=kJVERdYe-pk) | Day Traders MUST Use This In Their Trading |
| S31 | 2026-05-28 | [s26CyipIUIw](https://www.youtube.com/watch?v=s26CyipIUIw) | My 70% Win-Rate iFVG Model (Just copy this) |
| S32 | 2026-05-30 | [Nm1FiKO8kgI](https://www.youtube.com/watch?v=Nm1FiKO8kgI) | The Market Leaves "Clues" Before A Reversal (Study this) |
| S33 | 2026-06-06 | [WTDgRf4RsV4](https://www.youtube.com/watch?v=WTDgRf4RsV4) | The iFVG Model That Changed My Entire Trading (70% Win-Rate) |
| S34 | 2026-06-09 | [qiKSor4iC9g](https://www.youtube.com/watch?v=qiKSor4iC9g) | Can't Find A Profitable Strategy? Watch This. |
| S35 | 2026-06-10 | [QmNDaVIgA4Q](https://www.youtube.com/watch?v=QmNDaVIgA4Q) | This Trade Made $1k in 15 Minutes (Full Recap) |
| S36 | 2026-06-13 | [Eu5Sk7UT3r8](https://www.youtube.com/watch?v=Eu5Sk7UT3r8) | The Market Is SCRIPTED And I'll Prove It In 10 Mins |
| S37 | 2026-06-18 | [6nVq3RVGQFw](https://www.youtube.com/watch?v=6nVq3RVGQFw) | How I Get A 76% Win-Rate Trading NY Session (90% Mechanical) |
| S38 | 2026-06-21 | [GiJIqjQxHyk](https://www.youtube.com/watch?v=GiJIqjQxHyk) | I Only Trade During This "Unfair" 20 Minute Window (2x Your Win-Rate) |
| S39 | 2026-07-07 | [Yu-k9IIuCi0](https://www.youtube.com/watch?v=Yu-k9IIuCi0) | This Is Your Sign To Start Trading A 1:1 RR (Doubled My Win-Rate) |
| S40 | 2026-07-13 | [4hkNrWlK46k](https://www.youtube.com/watch?v=4hkNrWlK46k) | I Skip Every Trade That Fails These 3 Filters (90% Mechanical) |
| S41 | 2026-07-15 | [vi5Sn8m9Y5A](https://www.youtube.com/watch?v=vi5Sn8m9Y5A) | You Don't Need A Better Strategy, You Just Need This... |
| S42 | 2026-07-18 | [jRpP406bO0M](https://www.youtube.com/watch?v=jRpP406bO0M) | The "8AM" Model That Plays Out 68.9% Of The Time |
| S43 | 2026-07-20 | [CsjPRD_gsRU](https://www.youtube.com/watch?v=CsjPRD_gsRU) | The "9:30 Manipulation" Judas Swing Model (Fastest Trade Ever) |
| S44 | 2026-07-23 | [1fXiaKYS6Yk](https://www.youtube.com/watch?v=1fXiaKYS6Yk) | Po3 + iFVG = Holy Grail Trading Strategy |
| S45 | 2026-07-25 | [IYuxRk-Ru0M](https://www.youtube.com/watch?v=IYuxRk-Ru0M) | Your Trading Strategy Will FAIL Unless You Know This... |
| S46 | 2026-07-29 | [-Xjy36HCeXA](https://www.youtube.com/watch?v=-Xjy36HCeXA) | My "One Setup For Life" (Warning: Will Change Your Trading Forever) |
| S47 | 2026-08-01 | [jBBI66Hcr3w](https://www.youtube.com/watch?v=jBBI66Hcr3w) | The First Move At 9:30 Is A TRAP (How I Catch The Real One) |
| S48 | 2026-08-03 | [37-lhx6yDmI](https://www.youtube.com/watch?v=37-lhx6yDmI) | LRL + iFVG = Gold Standard Trading Strategy |
| S49 | 2026-08-05 | [WWsi688Uce4](https://www.youtube.com/watch?v=WWsi688Uce4) | My Proven 5 Min Pre-Market Routine (Never Hesitate Again) |
| S50 | 2026-08-12 | [gFgkDmmhd7U](https://www.youtube.com/watch?v=gFgkDmmhd7U) | The Last Trading Model You'll Ever Need (DTE Method Explained) |
| S51 | 2026-08-17 | [Ch-TDnUAnLY](https://www.youtube.com/watch?v=Ch-TDnUAnLY) | STOP Trading iFVGs Like This (Costing You $$$) |
| S52 | 2026-08-20 | [P61pyqU0dy8](https://www.youtube.com/watch?v=P61pyqU0dy8) | The Most PERFECT Trade You Can Take Every Day at 9:30am |
| S53 | 2026-08-29 | [hNVJCl7ut0s](https://www.youtube.com/watch?v=hNVJCl7ut0s) | My 70% Win-Rate Mechanical Trading Strategy (2026 Trading Course) |
| S54 | 2026-09-03 | [bTHTyNAJ_3E](https://www.youtube.com/watch?v=bTHTyNAJ_3E) | The NQ/ES Trick That Confirms My Entry (True Manipulation) |
| S55 | 2026-09-05 | [LibT4ZOYFF4](https://www.youtube.com/watch?v=LibT4ZOYFF4) | This Trading Checklist Reduced My "Dumb" Losses By 70% |
| S56 | 2026-09-08 | [uUwXnKL96Lw](https://www.youtube.com/watch?v=uUwXnKL96Lw) | The Secret Behind My Most Profitable Trading Strategy In 2026 (Po3 Made Simple) |
| S57 | 2026-09-10 | [uohfaCP-ITI](https://www.youtube.com/watch?v=uohfaCP-ITI) | How I Secured More Payouts Using This 9:30am Setup (DTE Trade Recap) |
| S58 | 2026-09-19 | [Pmvr95teBow](https://www.youtube.com/watch?v=Pmvr95teBow) | How I Tell Good AMD From Bad AMD (My "True" Accumulation Rule) |
| S59 | 2026-09-21 | [2uTW8b5IBhM](https://www.youtube.com/watch?v=2uTW8b5IBhM) | You Don’t Need A Better Strategy, Just Use This… |
| S60 | 2026-09-23 | [GBh804v5NUM](https://www.youtube.com/watch?v=GBh804v5NUM) | How I Trade The "Failed Judas Swing" (Stupidly High Win-Rate) |
| S61 | 2026-09-26 | [DRGdxPl4yuY](https://www.youtube.com/watch?v=DRGdxPl4yuY) | 1 Session, 1 Setup, 1 Trade Every Day (One Setup For Life) |
| S62 | 2026-09-29 | [7fsdlBgJlQ4](https://www.youtube.com/watch?v=7fsdlBgJlQ4) | MASTER Day Trading in 2026 (Complete Free Course) |
| S63 | 2026-10-01 | [SXXEEAdNCiw](https://www.youtube.com/watch?v=SXXEEAdNCiw) | 1 Session, 1 Setup, Every Day On REPEAT (DTE Method) |
| S64 | 2026-10-09 | [akR5cwUsfJI](https://www.youtube.com/watch?v=akR5cwUsfJI) | How I “Front-Run” iFVGs For A Higher R:R (Without Waiting For Confirmation) |
| S65 | 2026-10-10 | [czkg5q2uyfc](https://www.youtube.com/watch?v=czkg5q2uyfc) | Free Masterclass: How I Find The Draw On Liquidity With A 70% Accuracy Every Day |
| S66 | 2026-10-14 | [BZjoI0yUNfs](https://www.youtube.com/watch?v=BZjoI0yUNfs) | The Best Mechanical Trading System On Youtube (DTE Method) |
| S67 | 2026-10-16 | [ULydc6_0Cag](https://www.youtube.com/watch?v=ULydc6_0Cag) | The SAME Setup Plays Out Every Single Day (One Setup For Life) |
| S68 | 2026-10-17 | [LKn-BAxtsZY](https://www.youtube.com/watch?v=LKn-BAxtsZY) | I Was Green 76% of Trading Days Last Month (My Exact Strategy) |
| S69 | 2026-10-20 | [DTQd_nN_epo](https://www.youtube.com/watch?v=DTQd_nN_epo) | Backtesting My 80%+ Win-Rate Trading Strategy To Prove Its Edge |
