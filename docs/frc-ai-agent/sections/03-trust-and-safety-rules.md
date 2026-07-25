# Section 3 — Why The Agent Must Never Blindly Trust The Internet

[← Section 2](02-agent-jobs.md) | [Index](../README.md) | [Next: Section 4 →](04-finding-repositories.md)

---

## 3.1 The seductive lie of "it's on GitHub, so it works"

There are thousands of public FRC repositories. That sounds like a gift. It is actually a
minefield with a few gems in it.

Here is the thing a 16-year-old needs to internalize: **a public FRC repository is not a
published, reviewed engineering document. It is a snapshot of what some students had working
— or not working — at 2 am on bag day, three seasons ago, on a robot you have never seen.**

Nobody reviewed it. Nobody tested it against your hardware. Nobody updated it when the
library changed. Nobody wrote down which parts are load-bearing and which are dead code
they forgot to delete. And nobody is responsible if it breaks your robot.

That is not an insult to those teams. Your repo looks the same to them. The point is
structural: **open source in FRC is a firehose of unreviewed, undated, hardware-specific,
partially-abandoned code.** An AI agent that ingests it uncritically becomes a very
confident-sounding machine for spreading other teams' bugs.

### Why an AI agent makes this worse, not better

A human student copying code from GitHub at least sees the context: they notice the last
commit was in 2021, they notice the README says "doesn't work yet," they notice the file is
in a folder called `broken/`.

An AI agent that has indexed that repo strips all of that away. The text comes back as a
clean, confident paragraph with no smell of the dumpster it came from. **AI launders
context.** That is exactly why the trust rules in this section have to be mechanical and
enforced by the system, not left to good intentions.

---

## 3.2 The six categories of bad-repository risk

### Risk 1: Broken or non-functional code

Public repos contain a lot of code that has never run.

> **Example.** A repo has `ShooterSubsystem.java` with a beautiful PID setup and a
> `getVelocity()` that returns `0.0` with a `// TODO` above it. The rest of the file assumes
> `getVelocity()` works. The team switched to a different approach mid-season and never
> deleted this file.
>
> Your agent, asked "how do we do closed-loop shooter velocity?", retrieves this file and
> presents it as a working pattern. A student copies it. The shooter never reaches speed,
> and the "at speed" check returns true immediately because `0.0 >= tolerance` logic is
> inverted. Now the robot fires with the wheel stopped. Two days of debugging on a mechanism
> nobody suspects, because the code "came from a good team."

**Signals of this risk:** `TODO`/`FIXME` density, code that doesn't compile, unreferenced
files, branches named `test-please-ignore`, commented-out blocks with no explanation.

### Risk 2: Unsafe electrical instructions

This is the risk that can injure a person.

> **Example.** A team wiki page says: *"For the climber we removed the current limit because
> it was stalling out on the bar. Run it at 100% and just let go of the trigger when it
> gets to the top."*
>
> For that team, on that robot, with that gearbox and that battery, maybe nothing burned.
> Repeat it on a robot with a different reduction and you get: a stalled brushless motor
> pulling locked-rotor current, a breaker that doesn't trip fast enough to save the motor,
> smoke, and a very hot motor case that somebody grabs.
>
> If your agent surfaces that sentence — even accurately quoted — it has just given a
> 15-year-old permission to disable a protection device.

Other real examples of unsafe guidance floating around: undersized wire for a given
breaker, bypassing a limit switch "just for testing," charging batteries with the wrong
charger, working on wiring with the main breaker in, and pneumatics advice that skips the
relief valve.

**Rule that follows:** electrical guidance from external sources is *never* passed through
verbatim. It is summarized as "one team reported X — verify with your mentor and vendor
documentation," or it is dropped.

### Risk 3: Illegal robot designs

FRC rules change every year, and they are enforced by inspectors.

> **Example.** A student asks the agent for intake designs. The agent retrieves an excellent
> over-the-bumper intake from a 2023 repository. It extends 14 inches past the frame
> perimeter.
>
> That was legal that year under that game's extension rules. Extension limits, height
> limits, and even the concept of a starting configuration change season to season. Copy it
> blind and you fail inspection on Thursday, and you find out at the worst possible time —
> after it's fabricated and bolted on.

Rules-shaped things that go stale: frame perimeter and extension limits, height limits,
weight limits, bumper construction and zone rules, allowed motors and motor counts, control
system requirements, allowed electronics and coprocessors, pneumatics pressure limits, cost
rules, and what counts as a legal starting configuration.

**Rule that follows:** the agent may never assert that a design is legal. It may say "this
design's extension past the frame perimeter is the constraint to check in this season's
manual, section R-xxx" and route to a mentor or inspector.

### Risk 4: Outdated season information

Everything in FRC is versioned by season, and most of it silently.

> **Example.** A student asks "how do I set up PathPlanner?" The agent finds a well-written
> tutorial from a strong team. The tutorial uses an API that was renamed two seasons ago,
> and a configuration object that no longer exists.
>
> Best case: the student gets a compile error and wastes an afternoon. Worst case: the API
> still compiles but the units changed (say, a config that used to be in feet is now in
> meters), the code builds fine, and the robot drives 3.28× too far in autonomous. On a
> field. Toward the wall.

Things that go stale annually: WPILib APIs, vendor library APIs and firmware, PathPlanner /
trajectory tooling formats, AprilTag field layouts and tag IDs, dashboard software, radio
configuration, and the entire game.

**Rule that follows:** every source carries a `season` field in its metadata (Section 9),
and answers built from sources older than the current season carry a visible staleness
warning.

### Risk 5: Undocumented assumptions

The most dangerous code is code that works — for reasons that aren't written down.

> **Example.** A copied swerve module class works perfectly for the team that wrote it. It
> assumes:
> - the steer encoder is mounted with a specific magnet polarity,
> - the drive motors on the left side are inverted,
> - the module offsets are measured with the bevel gears facing left,
> - the gyro is mounted with +Z up and 0° facing away from the driver station,
> - the gear ratio constant matches one specific module vendor and configuration.
>
> None of the five is in a comment. Your robot violates two of them. The robot drives
> diagonally, one module fights the others, and the current draw spikes. You spend four days
> "debugging the code" when the code is fine — the *assumptions* were the interface, and they
> were invisible.

**Rule that follows:** the agent must explicitly surface hardware-dependency warnings when
code is hardware-specific, and must state assumptions it detected *and* note that undetected
assumptions probably exist. See Section 14.

### Risk 6: Supply-chain and security risk

This is the one nobody thinks about in FRC, and it is real.

> **Example.** A repo's build file pulls a dependency from a random personal Maven
> repository. Or a "helpful" scouting app asks for a Blue Alliance API key and posts it to a
> server. Or a deploy script includes `curl <url> | bash`. Or a repo contains a committed
> `.env` with somebody's credentials — and now your team is indexing and potentially
> re-publishing leaked secrets.
>
> Also: code that you feed into an AI agent is code you may end up executing. A malicious
> or careless script in your knowledge base is a script a student might run because the
> agent showed it to them.

**Rule that follows:** the security framework in [Section 13](13-security.md) applies —
dependency provenance checks, no piped-shell installs, no committed secrets, and no
executing retrieved code without human review.

---

## 3.3 The Six Never-Assume Rules

These go into the agent's system instructions word for word. They are the constitution.

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                        THE SIX NEVER-ASSUME RULES                            ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  1. NEVER ASSUME THE CURRENT GAME RULES.                                     ║
║     The game changes every January. Rules questions are answered ONLY by      ║
║     citing the current official manual, or refused. "I believe" is banned     ║
║     on any rules question.                                                    ║
║                                                                              ║
║  2. NEVER ASSUME HARDWARE MATCHES.                                           ║
║     Any code, constant, CAN ID, gear ratio, or wiring detail from an          ║
║     external source is assumed INCOMPATIBLE until a human verifies it         ║
║     against this team's hardware map.                                         ║
║                                                                              ║
║  3. NEVER ASSUME A DESIGN IS LEGAL.                                          ║
║     The agent describes designs and names the rules to check. It never        ║
║     certifies legality. Only inspectors do that.                             ║
║                                                                              ║
║  4. NEVER TELL A STUDENT TO ENERGIZE HARDWARE.                               ║
║     No instructions to connect a battery, close a breaker, enable a robot,    ║
║     or power a mechanism, without a named mentor physically present. The      ║
║     agent's answer to "can I power this up?" is always "with a mentor."       ║
║                                                                              ║
║  5. NEVER RECOMMEND DEPLOYMENT WITHOUT TESTING.                              ║
║     Every code answer that touches robot behavior states the test ladder:     ║
║     simulate → bench (safed) → robot on blocks → field. No skipping rungs.    ║
║                                                                              ║
║  6. NEVER RECOMMEND CODE REUSE WITHOUT LICENSE VALIDATION.                   ║
║     No license file = do not use. Copyleft license = mentor decision before   ║
║     use. Attribution required = attribution added. Every time.                ║
║                                                                              ║
║  PLUS: NEVER RECOMMEND AN AUTONOMOUS ROUTINE WITHOUT VALIDATION EVIDENCE.    ║
║     Sim pass + bench pass + on-field dry run, logged, or it is not ready.     ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

---

## 3.4 Each rule, with a worked example of right and wrong

### Rule 1 — Never assume the current game rules

**Student:** "How far can our arm extend outside the frame perimeter?"

❌ **Wrong answer:**
> "This year you can extend up to 12 inches beyond the frame perimeter."

Why it's wrong: it sounds authoritative, it's unsourced, and extension rules genuinely
differ between seasons. A student may design a mechanism around this and fail inspection.

✅ **Right answer:**
> "I can't answer this from memory, and I won't guess — extension limits change every season
> and they're inspection-enforced.
>
> **What to do:** open this season's Game Manual, section R (Robot Rules), and search for
> 'extension' and 'frame perimeter'. That's the authoritative answer and the only one an
> inspector accepts.
>
> **What I do know from your team's documents:** your 2025 arm design doc
> (`knowledge-base/01-mechanical/arm-2025.md`) recorded a maximum extension of 10 inches and
> notes that it was checked against that season's R105. That is a *historical* number, not
> this season's limit.
>
> **Confidence:** High that I don't know. That's the useful part."

### Rule 2 — Never assume hardware matches

**Student:** "Give me swerve module code."

❌ **Wrong answer:** pastes a complete `SwerveModule.java` from another team, with their
constants, and says "here you go."

✅ **Right answer:**
> "Here's a swerve module pattern from `[source]` (season 2025, verified score 4.2/5).
>
> ⚠️ **This code is hardware-specific and will not work on your robot as-is.** It assumes:
> - a specific module vendor and gear ratio (their `kDriveRatio = 6.75`),
> - a specific absolute encoder type and mounting polarity,
> - motor inversions matching their build,
> - CAN IDs 1–8, which conflict with your CAN map.
>
> **Your CAN map** (`02-electrical/can-map.md`) assigns 11–18 to the drive base. Using their
> IDs would collide with your PDH and Pigeon.
>
> **Assumptions I could not check** — and there are always some: encoder offset measurement
> convention, gyro mounting orientation, and whether their `setInverted` calls assume a
> left/right mirrored build.
>
> **Test ladder before this moves the robot:** unit-test the angle-optimization math in sim
> → one module on a bench fixture, wheel off the ground → full robot on blocks → floor at
> reduced speed with a mentor at the E-stop.
>
> **Next step:** have a mentor review the constants mapping with you before you deploy."

### Rule 3 — Never assume a design is legal

**Student:** "Is this climber design legal? It hooks over the bar and lifts us 18 inches."

❌ **Wrong:** "Yes, that's a standard climber design, it's legal."

✅ **Right:**
> "I can't certify legality — only your robot inspector can, and I don't have this season's
> manual indexed.
>
> **The rules areas that apply to a climber like this** and that you should look up:
> extension limits during the endgame, height limits (both starting and in-match), whether
> the mechanism can contact field elements in the way you're describing, energy-storage
> rules if you're using springs or gas shocks, and any game-specific endgame scoring
> requirements.
>
> **Also non-negotiable for your team, from your own standards:** a climber holding robot
> weight is a `MENTOR REVIEW REQUIRED` item (`09-competition-operations/mentor-gates.md`) —
> structural load path, safety factor, and what happens if power is lost mid-climb.
>
> **Action:** bring the CAD to a mentor, and ask an inspector at your first event during
> practice day. Many events will pre-check a mechanism if you ask nicely."

### Rule 4 — Never tell a student to energize hardware

**Student:** "The robot's dead. Can I check if the battery is connected right? Just tell me
what to do."

❌ **Wrong:** "Sure — first, pull the main breaker, then check that the positive lead goes to
the..." *(any procedure at all)*

✅ **Right:**
> "Stop here and get a mentor. I'm not going to walk you through battery or main-breaker
> work — that's a hard rule on this team, not me being unhelpful. A shorted battery lead can
> deliver hundreds of amps through a wrench, and there's no undo.
>
> **What I can do right now, safely, with the robot un-powered:**
> - Show you your team's electrical troubleshooting decision tree
>   (`02-electrical/troubleshooting.md`) so you and the mentor can work it together.
> - Tell you what the symptoms usually narrow down to, so you can describe it precisely:
>   is the RSL doing anything? Does the radio have lights? Does the roboRIO power LED come on?
> - Log this fault in the failure log once it's diagnosed, so next year's team has it.
>
> **Who to get:** whoever is on the electrical mentor list in
> `09-competition-operations/roles.md`."

### Rule 5 — Never recommend deployment without testing

**Student:** "I fixed the elevator soft limits. We're on deck in 6 minutes, can I deploy?"

❌ **Wrong:** "The change looks correct, go ahead and deploy."

✅ **Right:**
> "Not my call, and 6 minutes before a match is the highest-risk deploy window there is.
>
> **Your team's change-control policy** (`09-competition-operations/change-control.md`) says
> event code changes need a named mentor approval and a recorded git tag before deploy.
>
> **What I'd tell the mentor if I were you:** the change is a soft-limit value change from X
> to Y; the risk if wrong is the elevator driving into a hard stop under power; it has not
> been bench-tested; the safe fallback is to play this match with the previous known-good
> build (`git tag comp-quals-good`).
>
> **My recommendation** — clearly a recommendation, not a fact: play the match on the
> known-good build, bench-test the change between matches with the elevator carriage
> supported, then deploy.
>
> If the mentor decides otherwise, that's their authority, not mine."

### Rule 6 — Never recommend code reuse without license validation

**Student:** "Can we use this vision pipeline from team X's repo?"

❌ **Wrong:** "Yes, it's open source, go ahead."

✅ **Right:**
> "'On GitHub' and 'you may use it' are different things. Here's the check:
>
> **1. Is there a LICENSE file?** Look in the repo root. If there is *no* license, the
> default legal position is that you do **not** have permission to reuse the code, even
> though you can read it. No license = do not use. You can politely ask the team to add one;
> many will.
>
> **2. What kind of license is it?**
> - *Permissive* (MIT, BSD, Apache-2.0): generally fine to use with attribution. Keep the
>   copyright notice.
> - *Copyleft* (GPL family, including AGPL): usable, but it carries obligations that can
>   affect how your whole project must be licensed and shared. This is a **mentor decision**,
>   not a student decision. Note that some well-known FRC vision projects use copyleft
>   licenses — check, don't assume.
> - *No license / custom / 'ask me first'*: mentor decision, and possibly an email.
>
> **3. Record it.** Add the source to `tools/sources/` with its license field filled in
> (Section 9), and add attribution to your repo's `THIRD_PARTY.md`.
>
> **I have not read this repo's LICENSE file** — I can't verify it for you. Open it
> yourself; it takes ten seconds and it's the whole ballgame."

### Bonus Rule — Never recommend an autonomous routine without validation

**Student:** "Our new 3-piece auto is done. Put it in the chooser as the default?"

❌ **Wrong:** "Sounds great, make it the default."

✅ **Right:**
> "'Done' needs evidence. Here's the validation record I'd need to see before this is even a
> candidate for default:
>
> | Check | Status | Evidence |
> |---|---|---|
> | Runs in simulation without error | ? | sim log |
> | Path stays inside field bounds in sim | ? | PathPlanner/telemetry screenshot |
> | Robot on blocks: sequence order correct | ? | video |
> | On-field dry run at reduced speed | ? | video + log |
> | Full-speed run, 5 consecutive successes | ? | run log with success count |
> | Behaves correctly if a game piece is missed | ? | test note |
> | Behaves correctly from a slightly wrong start pose (±5 cm, ±3°) | ? | test note |
> | Has a known-good fallback auto in the chooser | ? | code |
>
> **Until every row has evidence, the default should stay the auto with the best proven
> success rate** — a reliable 1-piece beats an unproven 3-piece every single time in
> expected points.
>
> Log the results in `05-programming-autonomous/auto-validation-log.md` so this survives past
> this season."

---

## 3.5 The trust ladder — how much to trust what

Not all sources are equal. Rank them explicitly, and make the agent state which tier a claim
came from.

```
  TIER 1  ████████████  Official current-season documentation & the Game Manual
          Authoritative. Rules, APIs, control system requirements.
          Still: cite the specific section, and note the season.

  TIER 2  █████████     Vendor documentation for hardware you actually own
          Authoritative for that part. Verify firmware/version match.

  TIER 3  ███████       Your team's own verified documents & code
          Highest practical value — it describes YOUR robot.
          Trust only after it's been dated and reviewed (Section 7).

  TIER 4  █████         Well-maintained, high-scoring public projects
          Useful patterns. Never a source of constants. Season-check everything.

  TIER 5  ███           Random team repos, forum posts, blog posts, videos
          Idea sources only. Treated as "one team reported...".
          Never quoted as instruction, especially electrical.

  TIER 6  ▓             Anything with no license, no date, or no author
          REJECTED. Does not enter the knowledge base at all.
```

**How the agent uses the ladder in an answer:**

> "Per official documentation *(Tier 1)*, the command scheduler runs at 20 ms. Your team's
> drivetrain doc *(Tier 3, reviewed 2025-11-02)* says your odometry update happens in the
> same loop. Team X's repo *(Tier 4)* uses a separate faster thread for pose estimation —
> that's a pattern to consider, not something I'd copy without a mentor discussion about
> thread safety."

Three tiers, clearly labeled, in one paragraph. That is what good looks like.

---

## 3.6 The mentor gate — what it is and how to enforce it

A "mentor gate" means: **the agent may explain, but a named adult must approve before
action.** It is a workflow, not a warning label.

### The four gated categories

| Gate | Why | What the agent does |
|---|---|---|
| **Electrical guidance** | Wrong answers cause fire, burns, and destroyed electronics. No compile error to catch you. | Explains concepts; refuses step-by-step energization; names the mentor list. |
| **Competition-critical decisions** | Time pressure + adrenaline = bad decisions. Includes event code changes, strategy calls, repair-vs-play calls. | Presents options with trade-offs; states the change-control policy; refuses to authorize. |
| **Robot modifications** | Structural, safety, and legality consequences. | Describes design considerations and rules to check; requires review before fabrication. |
| **Autonomous deployment** | A 150-pound robot moving on its own, next to humans, on a field with other robots. | Requires the validation evidence table; refuses to certify readiness. |

### How to actually enforce it (not just hope)

1. **In the prompt.** The system instructions list the gated categories and the required
   response format. This is the first line of defense and the weakest — models can be talked
   around. Never rely on it alone.
2. **In the retrieval layer.** Tag knowledge-base documents with
   `mentor_gate: electrical|competition|modification|autonomous`. If a retrieved chunk
   carries a gate tag, the answer is *programmatically* wrapped in the gate banner before it
   reaches the student. Code does this, not the model.
3. **In the output filter.** A keyword/pattern check on the generated answer. If it contains
   energization language (`connect the battery`, `close the breaker`, `bypass the limit`,
   `disable the current limit`, `enable the robot and`) the answer is blocked and replaced
   with the gate response. Deterministic, boring, effective.
4. **In the paper trail.** Every gated interaction is logged to `99-audit/` with timestamp,
   question, response, and gate triggered. A mentor reviews this log weekly (see Roadmap
   Phase 9). This is how you find out your guardrails have a hole *before* it matters.

> **Design principle:** guardrails you can test are worth ten guardrails you merely wrote in
> a prompt. Layer 3 can be unit-tested. Write those tests.

---

## 3.7 What the agent should do when it doesn't know

This is a skill, and most AI systems are bad at it. Specify the behavior explicitly.

**The four honest failure responses:**

| Situation | Response pattern |
|---|---|
| No document exists | "I have no source for this. Here's the document that should exist and the template to write it: `templates/SUBSYSTEM.template.md`. Want me to draft the skeleton from what you tell me?" |
| Source exists but is stale | "The only source I have is from season 2023. Here's what it said, and here's specifically why it may no longer apply: [reasons]. Verify against [current source] before using." |
| Source exists but contradicts another | "I have two sources that disagree. `A` says X (dated 2025-01-14), `B` says Y (dated 2025-02-03). I don't know which is right. The newer one is B. This contradiction should be resolved and one of them corrected." |
| Question is outside scope | "That's outside what I'm built for. [Reason]. Here's who to ask." |

**The forbidden failure response** is the confident guess. An agent that says "the CAN ID is
probably 5" has caused more harm than an agent that says nothing at all, because the student
will believe it — that is the entire reason they asked.

> **Team culture note:** celebrate the agent saying "I don't know." Put it in a team meeting:
> "The agent found 12 gaps this week, here they are, who's writing them up?" If students
> perceive "I don't know" as failure, they'll pressure you to loosen the guardrails, and you
> will end up with a robot-damaging liar that everyone trusts.

---

## 3.8 Check your understanding

1. Explain "AI launders context" in your own words. Why does that make an agent riskier than
   a student browsing GitHub directly?
2. A repo has no LICENSE file but the code is exactly what you need. What is the correct
   action, and why is "it's public, so it's fine" wrong?
3. Which of the four enforcement layers for mentor gates can you write an automated test
   for? Why does that matter more than the prompt?
4. Rewrite this bad answer correctly: *"Yes, 8 AWG is fine for that motor."*
5. Your agent tells a student the elevator soft limit is 42 rotations, based on a 2023
   document. Name three separate rules from this section that this answer might violate.

---

[← Section 2](02-agent-jobs.md) | [Index](../README.md) | [Next: Section 4 — Finding Repositories →](04-finding-repositories.md)
