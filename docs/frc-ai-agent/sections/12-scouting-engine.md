# Section 12 — Design The Scouting Engine

[← Section 11](11-knowledge-modules.md) | [Index](../README.md) | [Next: Section 13 →](13-security.md)

---

## 12.1 What scouting is actually for

Scouting exists to answer three questions:

1. **Who should we pick** (or, who will pick us) during alliance selection?
2. **How do we play this specific match** against these opponents with these partners?
3. **What can our alliance actually do together?**

Everything else is trivia. If your scouting system produces beautiful dashboards but the drive
team can't answer those three questions two minutes before a match, it has failed.

### Why teams' scouting fails

| Failure | What it looks like |
|---|---|
| **Too many fields** | 40 fields per match. Scouts can't keep up, so they guess. Garbage in. |
| **No reliability tracking** | You track scoring but not "did the robot die." A robot that averages 8 points but dies in 30% of matches is a *worse* pick than a reliable 6, and your data can't tell you. |
| **No inter-scout consistency** | Scout A's "3" is Scout B's "5" on defense. Averages across scouts are meaningless. |
| **Data dies after the event** | The single biggest loss (Section 1, Hole 5). Multi-season data is a genuine competitive advantage almost nobody has. |
| **No sample size awareness** | "1234 averages 12 points!" (n=1, and it was against the weakest alliance at the event.) |
| **Analysis nobody reads** | A 40-tab spreadsheet delivered 20 minutes into alliance selection. |

The AI agent's job is to fix the last three. It **cannot** fix the first three — those are
human process problems, and no amount of AI helps if the input data is garbage.

---

## 12.2 Architecture

```
   HUMANS OBSERVE                    PUBLIC DATA
   ┌──────────────┐                 ┌──────────────┐
   │ Match scouts  │                 │ Event API:   │
   │ (1 per robot) │                 │ schedule,    │
   │               │                 │ results,     │
   │ Pit scouts    │                 │ rankings,    │
   │ (interviews)  │                 │ computed     │
   │               │                 │ metrics      │
   │ Drive team    │                 └──────┬───────┘
   │ debriefs      │                        │
   └───────┬───────┘                        │
           │                                │
           ▼                                ▼
   ┌───────────────────────────────────────────────────┐
   │  DATA STORE  (08-scouting/data/, CSV or SQLite)    │
   │  Schemas defined in 08-scouting/schema/            │
   └───────────────────┬───────────────────────────────┘
                       │
                       ▼
   ┌───────────────────────────────────────────────────┐
   │  ANALYTICS LAYER  (deterministic Python)           │
   │  means, medians, rates, reliability, sample sizes  │
   │  ── NO AI HERE. Arithmetic must be reproducible.   │
   └───────────────────┬───────────────────────────────┘
                       │
                       ▼
   ┌───────────────────────────────────────────────────┐
   │  AI SUMMARIZATION LAYER                            │
   │  turns numbers + scout notes into readable         │
   │  summaries, comparisons, and DRAFT pick lists      │
   └───────────────────┬───────────────────────────────┘
                       │
                       ▼
   ┌───────────────────────────────────────────────────┐
   │  HUMANS DECIDE                                     │
   │  strategy lead + drive team + mentors              │
   │  → the actual pick list                            │
   └───────────────────────────────────────────────────┘
```

**The critical design decision: statistics are computed in plain code, not by the AI.** An AI
asked to average seven numbers may get it wrong, and you cannot audit it. Compute in Python,
hand the results to the AI, and let the AI do what it's good at: turning numbers and notes into
readable prose. Every number in a summary must be traceable to a deterministic calculation.

---

## 12.3 Data model 1 — Team profile

One record per team you encounter, persisting across seasons. This is the multi-season memory
almost no team has.

```yaml
# 08-scouting/data/teams/1234.yaml
team_number: 1234
team_name: "Example Robotics"
first_seen: 2023

seasons:
  - season: 2026
    drivetrain: swerve            # swerve | tank | mecanum | west-coast | other | unknown
    approx_weight_class: heavy    # light | medium | heavy | unknown
    primary_role: scorer          # scorer | defender | support | feeder | hybrid | unknown
    notes: "Fast cycles, weak defense resistance."
  - season: 2025
    drivetrain: tank
    primary_role: defender
    notes: "Pure defense bot, very effective."

history:
  - event: "2026-example-district"
    rank: 7
    record: "9-3-0"
    alliance: "picked 2nd by seed 1"
    playoff_result: "finalist"
    our_notes: "We picked them. Good call — reliable, coachable."
```

| Field | Type | Definition |
|---|---|---|
| `team_number` | int | FRC team number. Primary key. |
| `team_name` | string | Official name. |
| `first_seen` | year | First season we have data. |
| `seasons[]` | list | One entry per season observed. |
| `.drivetrain` | enum | Observed drivetrain type. `unknown` is valid and honest. |
| `.approx_weight_class` | enum | Rough class only. **Never** a specific weight — you didn't weigh their robot. |
| `.primary_role` | enum | How they actually played, not what they said. |
| `history[]` | list | Per-event outcomes and our own retrospective notes. |
| `.our_notes` | string | **Did our judgment turn out right?** The most valuable field here, and the one everyone omits. |

> **Why `our_notes` matters:** writing down "we passed on 5678 because our scouts said
> unreliable, and they went on to win the event" is how a team learns to scout better. Track your
> own accuracy.

---

## 12.4 Data model 2 — Pit scouting record

Filled once per team per event, by a student who walks the pits and talks to people.

```yaml
# 08-scouting/data/pit/2026-example-district/1234.yaml
team_number: 1234
event_key: "2026-example-district"
scouted_by: "C. Student"
scouted_at: 2026-03-06T10:15:00
interview_consent: true

drivetrain:
  type: swerve
  modules: "COTS, unidentified vendor"
  motors_reported: "brushless, 4 drive + 4 steer"
  notes: "Well built, clean wiring."

mechanisms:
  - name: intake
    present: true
    description: "Over-the-bumper roller intake."
    reported_capability: "ground pickup, ~1 s"
  - name: climber
    present: true
    description: "Two-stage hooks."
    reported_capability: "claims consistent, ~8 s"

autonomous:
  routines_reported: 3
  best_reported: "3 game pieces, source side"
  reliability_reported: "claims 80%"

programming:
  language_reported: java
  vision_reported: "AprilTag pose estimation, coprocessor"

robot_condition:
  build_quality: 4              # 1-5, subjective, scout's judgment
  wiring_quality: 4
  spares_visible: true
  pit_organization: 4

reported_vs_observed:
  discrepancies: "Claimed 80% auto reliability; we observed 2/5 in quals."

qualitative:
  strengths_reported: "Cycle speed, auto."
  weaknesses_reported: "Admitted the climber jams if approached off-angle."
  driver_experience: "2nd year driver, 3rd year team."
  coachability: "Very open, asked good questions about our robot."

photos: ["pit/2026-example-district/1234-front.jpg"]
```

| Field group | Purpose | Notes |
|---|---|---|
| `interview_consent` | Ethics | Ask before interviewing/photographing. Teams almost always say yes; asking is the point. |
| `drivetrain`, `mechanisms` | Capability inventory | What exists physically. |
| `.reported_capability` | Their claim | **Always labeled as reported, never as fact.** |
| `autonomous.*_reported` | Their claim | Compare to observation. |
| `robot_condition.*` | 1–5 scout judgment | Build/wiring quality correlates strongly with in-match reliability. Cheap signal, high value. |
| **`reported_vs_observed.discrepancies`** | The honesty check | Teams over-report. This field is where scouting gets good. |
| `qualitative.coachability` | Alliance fit | A slightly weaker robot with a great drive team often beats the reverse in playoffs. |

---

## 12.5 Data model 3 — Match scouting record

One record per **robot** per **match** — six records per match, so six scouts.

**Game-specific scoring lives in a nested `scoring` object** because the game changes every
January. The rest of the schema is stable across seasons, which means your analytics code
survives.

```yaml
# 08-scouting/data/matches/2026-example-district/qm14-red2.yaml
event_key: "2026-example-district"
match_key: "qm14"
match_type: qualification      # practice | qualification | playoff
team_number: 1234
alliance: red
station: 2
scout_id: "scout-07"
scouted_at: 2026-03-06T13:42:00
data_quality: good             # good | partial | unreliable

# ---- SEASON-SPECIFIC (redefine each January in 08-scouting/schema/) ----
scoring:
  auto:
    game_piece_a_scored: 2
    game_piece_a_missed: 0
    left_starting_zone: true
  teleop:
    game_piece_a_scored: 6
    game_piece_a_missed: 2
    game_piece_b_scored: 1
  endgame:
    attempted: true
    successful: true
    time_seconds: 9

# ---- SEASON-STABLE ----
cycles:
  count: 7
  fastest_seconds: 11
  average_seconds: 14

defense:
  played_defense: false
  defense_effectiveness: null   # 1-5, null if no defense played
  defended_against: true
  resisted_defense: 3           # 1-5, how well they kept working under defense

reliability:
  disabled: false
  disabled_at_seconds: null
  tipped: false
  mechanism_failure: false
  mechanism_failure_desc: null
  no_show: false
  brownout_suspected: false

driver:
  driver_skill: 4               # 1-5
  penalties_caused: 0
  awareness: 4                  # 1-5, field awareness

notes: "Very fast intake. Struggled once when defended in the corner — took ~6 s to escape."
```

### Every field, defined

| Field | Type | Definition | Why it exists |
|---|---|---|---|
| `event_key`, `match_key`, `match_type` | string/enum | Identity | Joins to public data |
| `team_number`, `alliance`, `station` | int/enum | Which robot | Station matters for video review |
| `scout_id` | string | Which scout | **Enables per-scout bias correction.** Do not skip this field |
| `scouted_at` | timestamp | When | Detects data entered after the fact from memory |
| `data_quality` | enum | Scout's own honesty flag | `partial` = looked away; `unreliable` = couldn't see. **Honest self-reporting beats fake completeness** |
| `scoring.*` | ints/bools | Season-specific counts | Redefined every January |
| `scoring.*.missed` | int | **Attempts that failed** | Accuracy is often more predictive than volume |
| `cycles.count` | int | Complete score cycles | Cycle time is the most transferable metric across games |
| `cycles.fastest/average_seconds` | int | Cycle timing | Fastest = potential; average = reality |
| `defense.played_defense` | bool | Did they defend | |
| `defense.defense_effectiveness` | 1–5 or null | How good was their defense | Null when not applicable — never 0 |
| `defense.defended_against` | bool | Were they defended | Context for a low score |
| `defense.resisted_defense` | 1–5 | Did they keep working under defense | **Highly predictive of playoff value** and almost never tracked |
| `reliability.disabled` | bool | Stopped functioning | The most important reliability field |
| `reliability.disabled_at_seconds` | int | When | Distinguishes "died at 5 s" from "died at 140 s" |
| `reliability.tipped` | bool | Tipped over | |
| `reliability.mechanism_failure` | bool | A mechanism broke | |
| `reliability.no_show` | bool | Didn't show up | |
| `reliability.brownout_suspected` | bool | Looked like a power problem | Distinguishes electrical from mechanical failure patterns |
| `driver.driver_skill` | 1–5 | Driver quality | |
| `driver.penalties_caused` | int | Penalties | |
| `driver.awareness` | 1–5 | Field awareness | Predicts playoff coachability |
| `notes` | free text | **What the numbers can't capture** | The single most valuable field in the whole schema |

### Keep it to ~15 numbers

A scout tracking one robot can reliably capture **10–15 data points per match.** Beyond that,
accuracy collapses and they start guessing. Adding a field is a real cost paid in the accuracy
of every other field. When you add one, delete one.

> **The `notes` field is not filler.** "Struggled when defended in the corner — took ~6 s to
> escape" is a strategic insight no numeric field will ever produce. Require one sentence of
> notes per match, minimum.

---

## 12.6 Data model 4 — Team performance summary (computed, never hand-entered)

Generated by the analytics layer. Every value carries its sample size.

```yaml
team_number: 1234
event_key: "2026-example-district"
computed_at: 2026-03-07T08:00:00
matches_scouted: 9
matches_played: 9
data_completeness: 1.0

scoring_summary:
  auto_points:      {mean: 6.2,  median: 7,  min: 0,  max: 8,  stdev: 2.4, n: 9}
  teleop_points:    {mean: 18.4, median: 19, min: 6,  max: 26, stdev: 5.9, n: 9}
  total_points:     {mean: 24.6, median: 26, min: 6,  max: 34, stdev: 7.1, n: 9}
  accuracy_a:       {rate: 0.86, attempts: 58, made: 50}

cycles:
  average_seconds:  {mean: 14.2, best: 11, n: 7}
  cycles_per_match: {mean: 6.8,  n: 9}

reliability:
  disabled_rate:        {rate: 0.11, events: 1, n: 9}
  mechanism_fail_rate:  {rate: 0.22, events: 2, n: 9}
  endgame_success_rate: {rate: 0.78, attempts: 9, successes: 7}
  tipped_rate:          {rate: 0.00, events: 0, n: 9}
  reliability_index:    0.72        # see formula below

defense:
  resisted_defense: {mean: 3.1, n: 5}
  played_defense_rate: {rate: 0.11, n: 9}

trend:
  first_half_total_points:  {mean: 21.0, n: 4}
  second_half_total_points: {mean: 27.4, n: 5}
  direction: improving

data_quality:
  scouts_involved: 4
  scout_variance_flag: false
  partial_records: 1
  unreliable_records: 0
```

### The reliability index

```
reliability_index = 1 − (0.50 × disabled_rate)
                      − (0.30 × mechanism_fail_rate)
                      − (0.20 × tipped_rate)
```

Weights are a team choice — write yours down in `08-scouting/schema/` and don't change them
mid-event. The point is that **reliability gets a single comparable number**, because "averages
8 points" and "averages 8 points but dies 1 match in 3" must not look the same on a pick list.

Worked: `1 − (0.5 × 0.11) − (0.3 × 0.22) − (0.2 × 0) = 1 − 0.055 − 0.066 = 0.879` → 0.88.
(The 0.72 above assumes different inputs; recompute, don't copy.)

### Every summary must carry `n`

A mean over 2 matches and a mean over 12 are different things. **Display them differently** —
the agent should render low-n values with a visible warning, e.g. `24.6 pts ⚠️(n=2)`.

---

## 12.7 Data model 5 — Team comparison

```yaml
comparison_id: "1234-vs-5678-second-pick"
generated_at: 2026-03-07T09:00:00
context: "second pick, we are seed 3"
teams: [1234, 5678]

metrics:
  - metric: total_points_mean
    1234: {value: 24.6, n: 9}
    5678: {value: 27.1, n: 8}
    advantage: 5678
    margin: 2.5
    significant: false          # margin < 1 stdev → not meaningful
  - metric: reliability_index
    1234: {value: 0.88, n: 9}
    5678: {value: 0.61, n: 8}
    advantage: 1234
    margin: 0.27
    significant: true
  - metric: resisted_defense
    1234: {value: 3.1, n: 5}
    5678: {value: 1.8, n: 4}
    advantage: 1234
    margin: 1.3
    significant: true

complementarity:
  our_weaknesses: ["slow endgame", "weak under heavy defense"]
  1234_addresses: ["endgame 78% success", "resists defense 3.1"]
  5678_addresses: ["higher raw scoring"]

recommendation_draft: >
  On raw points 5678 leads by 2.5 (not significant, within one stdev). On reliability
  1234 leads decisively (0.88 vs 0.61) and resists defense far better. For a playoff
  alliance where a dead robot loses the match outright, 1234 is the lower-variance pick.
  DRAFT ONLY — requires human review.
human_decision: null
human_rationale: null
```

The `significant` flag matters. **Most scouting differences are noise.** Marking a 2.5-point gap
over 9 matches as not significant stops the whole team from arguing about a difference that
isn't there.

---

## 12.8 Data model 6 — Pick list

```yaml
event_key: "2026-example-district"
our_team: 9999
our_seed_estimate: 3
generated_at: 2026-03-07T09:30:00
generated_by: "agent draft v3"
status: draft                 # draft | human-reviewed | final

our_capability_profile:
  strengths: ["fast cycles", "reliable auto (100%, n=9)"]
  weaknesses: ["no endgame", "poor under defense"]
  needs_from_partner: ["endgame", "defense resistance", "or strong defense"]

first_pick_list:
  - rank: 1
    team: 1234
    reason_draft: "Endgame 78% + resists defense 3.1 + reliability 0.88. Covers both gaps."
    concerns: "Mechanism failures 22% (n=9) — ask in the pits what failed."
    n: 9
  - rank: 2
    team: 5678
    reason_draft: "Highest raw scoring at the event (27.1, n=8)."
    concerns: "Reliability 0.61 — disabled in 2 of 8. High variance."
    n: 8

second_pick_list:
  - rank: 1
    team: 4321
    reason_draft: "Best pure defender observed (effectiveness 4.4, n=5). Reliable (0.94)."
    concerns: "Low scoring — only valuable if we out-score with two robots."
    n: 5

do_not_pick:
  - team: 8888
    reason: "No-show in 2 of 7 matches; 3 disabled. Reliability 0.31 (n=7)."
    note: "Data-based only. Verify in the pits — they may have fixed it."

human_review:
  reviewed_by: null
  reviewed_at: null
  changes_made: null
  final_approved_by: null
```

Note `status: draft` and every `human_review` field null. **The agent's output is never the pick
list.** It's a draft with reasoning attached, so humans argue about the right things.

Also note the `note` on `do_not_pick`. Data ages within an event; a team that fixed their robot
Friday night is a different team Saturday. Always send a human to look.

---

## 12.9 Data model 7 — Event analytics

```yaml
event_key: "2026-example-district"
computed_at: 2026-03-07T08:00:00
teams_at_event: 38
teams_scouted: 38
matches_scouted: 62
matches_total: 66
coverage: 0.94

distributions:
  total_points: {p25: 11.2, p50: 18.9, p75: 26.4, p90: 31.8, max: 38.1}
  auto_points:  {p25: 2.0,  p50: 4.5,  p75: 7.0,  p90: 8.0}
  endgame_success_rate: {teams_attempting: 24, mean_rate: 0.61}

thresholds:
  elite_scoring: 31.8        # p90 — "elite" defined by data, not vibes
  competent_scoring: 18.9    # p50
  reliable: 0.85             # reliability_index threshold

trends:
  scoring_inflation: "+18% mean total points from Friday to Saturday"
  note: "Teams improve within an event. Weight recent matches more heavily."

our_position:
  total_points_percentile: 78
  reliability_percentile: 92
  biggest_gap: "endgame — we are p10 among attempting teams"

data_health:
  scout_disagreement_flags: 3
  low_n_teams: [7777, 8888]
  scouts_with_outlier_patterns: ["scout-03"]
```

The `data_health` block is the part that makes the system trustworthy. `scouts_with_outlier_patterns`
means one scout's numbers consistently differ from others watching the same matches — that's a
training opportunity, handled kindly and privately, not a callout.

---

## 12.10 How the AI should summarize

The AI's job: turn deterministic numbers plus human notes into something a drive coach can read
in 60 seconds. Five required summary types.

### 1. Strengths

**Rules:** only from data; every claim gets a number and an `n`; rank by playoff impact, not
magnitude.

> **Team 1234 — Strengths**
> - **Reliable endgame:** 78% success (7/9). Event mean is 61%.
> - **Works under defense:** resisted-defense 3.1 (n=5) vs. event mean 2.2.
> - **Consistent scoring:** 24.6 pts mean, stdev 7.1 — narrower spread than most at this level.
> - **Improving:** 21.0 → 27.4 pts (first half → second half). Scout note qm14: "intake got
> noticeably faster after they changed something Friday night."

### 2. Weaknesses

**Rules:** data only, never characterization; give the mechanism where known; **never editorial**.

> **Team 1234 — Weaknesses**
> - **Mechanism failures in 22% of matches** (2/9). Both were intake-related per scout notes
> (qm7: "intake stopped mid-match"; qm22: "intake jammed, recovered after ~20 s").
> - **Auto variance:** 0–8 points. Failed entirely once.
> - **Not a defender:** played defense once, effectiveness not rated.
> **⚠️ Verify in the pits** — a mechanism failure they've since fixed changes this picture.

Note what's absent: no "they're unreliable," no "sloppy build." Data and mechanisms only. Your
notes may be seen by other teams, and FRC is a small community with a long memory.

### 3. Reliability

**Rules:** always separate "how good when working" from "how often working." Show the index and
its components.

> **Team 1234 — Reliability: 0.88 (good)**
> | Component | Rate | Detail |
> |---|---|---|
> | Disabled | 11% (1/9) | qm18, at 84 s, brownout suspected |
> | Mechanism failure | 22% (2/9) | both intake |
> | Tipped | 0% | |
> | No-show | 0% | |
> **Read:** when working they're a 26-point robot. In ~1 of 3 matches something goes wrong,
> usually the intake and usually recoverable. For a 3-match playoff series, expect roughly one
> degraded match.

That last sentence is what a drive coach actually needs.

### 4. Partner fit

**Rules:** must reference *our own* capability profile; must state what gap is filled and what
gap remains.

> **Team 1234 — Fit with us (9999)**
> **Our gaps:** no endgame; poor under defense.
> **They fill:** endgame (78%) and defense resistance (3.1 vs. our 1.9).
> **Still open:** neither of us plays defense. A 3rd robot that defends becomes valuable.
> **Compatibility risks:** both of us cycle through the same field area — possible traffic. Scout
> note qm14 mentions them "struggling in the corner," which is where we also stage.
> **Non-data factor:** pit scouting rated them highly coachable, 2nd-year driver. Playoff
> communication matters and doesn't show up in any of these numbers.

### 5. Strategy

**Rules:** labeled as **suggestions**, always. Must cite the data behind each. Must state what
would change the suggestion.

> **Match 42 suggestions — us + 1234 vs. 4321 + 8888 + 2468**
> **Facts:**
> - 4321 is the event's most effective defender (4.4, n=5).
> - 8888 reliability 0.31 (n=7) — likely to have problems.
> - 1234 resists defense well (3.1); we do not (1.9).
> **Suggestions (not decisions):**
> 1. Expect 4321 to defend the weaker of us — probably us. **Consider** letting 1234 take the
>    contested cycles while we work the open side.
> 2. **Consider** not contesting 8888 — if they break on their own, defending them wastes our
>    cycles.
> 3. Both of us should get endgame started early; 1234's endgame takes ~9 s.
> **What would change this:** if 8888 has been fixed, item 2 is wrong. If 4321 defends 1234
> instead, swap roles. **Drive team and coach decide. This is a starting point for your
> discussion, not a plan.**

---

## 12.11 Why the AI must never replace human scouting

This is not a disclaimer. It is a design constraint with concrete reasons.

### Reason 1: The AI cannot see the match

It has no eyes. Every number it uses came from a human watching a robot. **No humans watching =
no data = no analysis.** An "AI scouting system" with no scouts is a system that confidently
analyzes an empty table.

### Reason 2: The most valuable observations are unquantifiable

Real scout notes that changed real picks:

- "Their driver looked at their coach before every cycle — inexperienced but coachable."
- "They fixed something Friday night; Saturday they were a different robot."
- "Their intake works fine but only from one specific approach angle."
- "The whole pit crew was calm during a major repair. That's a playoff team."
- "They played defense badly but *chose* to — they understood the strategy."

None of these are fields in any schema, and all of them are decisive. **The `notes` field exists
because the schema can never be complete.**

### Reason 3: Data is always incomplete and biased

Nine matches is a tiny sample. Every robot's numbers depend on its partners, its opponents, its
match schedule, and whether it played a strong alliance early. A human who watched the matches
knows that 1234's bad score in qm7 was because their partner died at 10 seconds. The number
alone says "bad match."

### Reason 4: Alliance selection is a human negotiation

You're choosing teammates for the most stressful hour of the season. Communication, attitude,
willingness to play a support role, and whether your drive teams can work together are decisive
— and invisible to data. Teams that pick purely on statistics lose to teams that pick on
statistics *plus* judgment.

### Reason 5: Accountability

If the pick is wrong, a human must own it. "The AI told us to" is not a decision, and a team
that outsources its judgment stops developing judgment. **The students' ability to make good
strategic decisions is the actual educational point of scouting.** An AI that replaces that has
destroyed the value it was meant to serve.

### Reason 6: Adversarial reality

Other teams know they're being scouted. Robots get fixed, sandbagged, and reconfigured between
Friday and Saturday. Pit interviews contain optimism. A human notices when the story doesn't
match the robot. Data lags reality by exactly as long as it takes to collect it.

### The division of labor

| Humans do | AI does |
|---|---|
| Watch matches and record observations | Aggregate, compute, and check arithmetic |
| Write qualitative notes | Surface relevant notes when asked |
| Pit interviews | Compare reported vs. observed |
| Judge attitude, coachability, driver skill | Flag low sample sizes and data quality problems |
| **Make the pick list** | **Draft a starting point with reasoning** |
| Make strategy calls | Lay out data and suggestions |
| Own the outcome | Show its work |

### The rule, stated for the agent's instructions

```
The scouting module produces DRAFTS and SUMMARIES. It never produces decisions.
Every pick list is status: draft until a named human reviews it.
Every strategy output is labeled "suggestion" and names what would change it.
If no human scouting data exists for a team, the answer is "we have no data on
them" — never an inference from public results alone presented as observation.
```

---

## 12.12 Getting started with scouting

| Week | Do this |
|---|---|
| **1** | Define your season schema. Pick **12 fields maximum.** Write it in `08-scouting/schema/`. |
| **2** | Build the simplest possible collection method. Paper + a data-entry student beats a broken app. If you build an app, it must work offline — event wifi is unreliable and often restricted. |
| **3** | Train scouts. Watch match video together, all scouting the same robot, then compare. **Disagreements are the training.** Repeat until scouts agree within ~1 point. |
| **4** | Write the analytics script. Plain Python, deterministic, tested against hand-computed examples. |
| **5** | At the event: collect, compute nightly, produce summaries. |
| **6** | After: import into the team profiles, write `our_notes` on whether your judgment was right. |

### Non-negotiables

- **One scout per robot.** Not one scout per alliance.
- **`scout_id` on every record.** Without it you can't correct bias.
- **`data_quality` self-reported.** Honesty beats fake completeness.
- **One sentence of notes per match, minimum.**
- **Compute stats in code, never in the AI.**
- **Nightly recompute during the event**, not once at the end.
- **Archive the data at season end** into `08-scouting/data/` in git. This is the asset that
  compounds — a team with five seasons of scouting data on the teams in their district has an
  advantage that cannot be bought.

---

## 12.13 Check your understanding

1. Why are statistics computed in Python rather than by the AI?
2. Why does every summary number need its `n` displayed?
3. A team averages 30 points (n=8) with reliability index 0.55. Another averages 22 (n=9) with
   0.94. Which is the better second pick, and what else do you need to know?
4. Give three observations a human scout can make that no schema field will ever capture.
5. Write the refusal for: "the agent's pick list is good enough, let's just use it."

---

[← Section 11](11-knowledge-modules.md) | [Index](../README.md) | [Next: Section 13 — Security and Trust →](13-security.md)
