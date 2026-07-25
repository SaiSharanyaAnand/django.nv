# Section 1 — Start With The Big Picture

[← Index](../README.md) | [Next: Section 2 →](02-agent-jobs.md)

---

## 1.1 The problem nobody puts on the awards banner

Every FRC team has an invisible disaster on a repeating four-year timer. It is called
**graduation.**

Think about who actually knows how your robot works right now. Probably three or four
students. The one who wrote the swerve code. The one who wired the CAN bus and knows which
connector is flaky. The one who ran scouting and remembers that team 9999 always breaks in
match 4. The one who knows why the intake is at 37 degrees and not 40.

Now delete all of them in June.

That is not a metaphor. That is the school calendar. And unlike a hardware failure, nobody
notices this failure until October, when a sophomore opens last year's code and finds:

```java
// TODO: fix this later
public static final double kShooterAngle = 0.7312;  // don't change!!
```

Nobody on the team knows what 0.7312 means. Nobody knows what breaks if you change it.
Nobody knows if it is radians, rotations, or a motor duty cycle. The student who wrote it
is at college now and does not answer Discord.

So the team re-derives it. That takes three weeks of build season. Which is why the robot
is late. Which is why autonomous never gets tested. Which is why you lose Quals 8 by four
points.

**Knowledge loss is not an inconvenience. It is a competitive loss and a safety risk.**

---

## 1.2 What exactly gets lost

Knowledge does not vanish all at once. It leaks out through six specific holes.

### Hole 1: Code knowledge

What is lost: *why* the code is written the way it is.

The code itself survives — it's in git. What dies is the reasoning.

> **Real example.** Last season's `DriveSubsystem.java` calls `setSmartCurrentLimit(38)`
> on each drive motor. Not 40. Not 30. Thirty-eight.
>
> A senior picked 38 because at 40 the breakers tripped during defense at the district
> event, and at 35 the robot got pushed around. That number is the result of a whole
> Saturday of testing.
>
> Next season, a new student "cleans up the magic numbers" and rounds it to 40. Three
> matches later the robot browns out while being defended and nobody knows why.

The number survived. The reason did not. **The reason was the valuable part.**

### Hole 2: CAD knowledge

What is lost: the design intent and the failure history.

> **Real example.** The intake pivot uses a 1:64 reduction and a hard stop at 112°. Why
> 112? Because at 115° the intake collides with the bumper when the elevator is down. That
> collision happened once, at a competition, and cost the team a match.
>
> The CAD file shows 112°. It does not show the crash. Next year's design team, working
> from the "known-good" intake, moves the pivot mount up 20 mm for packaging reasons — and
> reintroduces the collision, because the constraint they violated was never written down.

CAD files record *what*. They almost never record *what we tried that failed*, and that is
the expensive half.

### Hole 3: Wiring and electrical knowledge

What is lost: the physical map, and the gotchas.

> **Real example.** Your CAN bus is a daisy chain. The knowledge that "the CANcoder on the
> back-right module has to be the last device before the terminating resistor, because when
> we put it in the middle we got intermittent CAN faults" exists in exactly one student's
> head.
>
> That student graduates. Next year the bus gets rewired in a tidier order. The robot
> develops a CAN fault that appears only under vibration — the hardest class of bug there
> is. Two weeks gone.

Electrical knowledge is the most dangerous kind to lose, because a wrong guess here does
not produce a compile error. It produces smoke, a melted connector, or a burn on somebody's
hand.

### Hole 4: Autonomous knowledge

What is lost: the tuning, the field assumptions, and the failure modes.

> **Real example.** Your best auto scores three pieces. It works from exactly one starting
> position, and only if the robot is pushed against the field wall before the match, and
> only on a carpeted field (on the practice field's smooth concrete the wheels slip and the
> path overshoots by 20 cm).
>
> None of that is in the code. It lives in the drive coach's habits. New drive coach, new
> season: the auto "randomly" fails and gets abandoned. Nine points a match, gone.

### Hole 5: Scouting knowledge

What is lost: everything, usually within a week.

Scouting data is the most reliably destroyed knowledge in FRC. It lives in a spreadsheet on
one student's Google account, shared with nobody, named `Scouting FINAL v3 (2).xlsx`. When
that student graduates, the account goes dormant. Even if the file survives, the *meaning*
does not: what did the "Defense" column's 1–5 scale actually mean? Who decided team 1234
was "unreliable"? Was that a robot problem or one bad match with a dead battery?

Next season the team starts scouting from scratch, makes the same rookie mistakes (too many
fields, no reliability tracking, no inter-scout consistency), and produces a pick list the
drive team quietly ignores.

### Hole 6: Team lessons learned

What is lost: the process wisdom that keeps you out of trouble.

- "Always bring two spare radios, we've had one fail at every event since 2019."
- "Charge batteries in rotation and label them; the one with the blue tape is weak."
- "Never let the pit crew change code between quals and playoffs without a mentor present."
- "Bag the practice bot bumpers separately or inspection takes an extra hour."

This is the knowledge that separates a team that looks calm at competition from one that
looks like a fire drill. It is 100% oral tradition, and oral tradition dies with the
generation that holds it.

---

## 1.3 Why the usual fixes don't work

Teams have tried to solve this. Here is why the standard attempts fail.

| Attempt | Why it fails |
|---------|--------------|
| "Write better comments" | Comments explain the line, not the season. And nobody writes them at 11 pm on bag day. |
| "Make a team wiki" | Writing costs effort now, pays off in a year, for someone else. Wikis go stale in eight weeks and then people stop trusting them, which makes them useless even where they're right. |
| "Keep a binder" | Binders are not searchable. A 200-page binder is a place where knowledge goes to be safely forgotten. |
| "Alumni Discord" | Depends on a volunteer answering a ping. Response time: 3 days to never. |
| "Just read the git history" | 4,000 commits named "fix". Good luck. |

The common failure: **all of them require a human to search, and searching is harder than
asking.** Students who need an answer at 9 pm during build season will always ask the nearest
person instead of searching a wiki. When that person graduates, the chain breaks.

---

## 1.4 What an AI agent changes

An AI agent flips the interface from *searching* to *asking* — while keeping the answer
anchored to real documents.

```
   THE OLD WAY                        THE AGENT WAY
   ───────────                        ─────────────
   Student has question               Student has question
        │                                  │
        ▼                                  ▼
   Ask the one senior who knows       Ask the agent (any hour, any day)
        │                                  │
        ├─ Senior is here → answer         ▼
        │                             Agent searches team knowledge base
        └─ Senior graduated → ???           │
                                            ▼
                                       Answer + link to the actual file
                                            │
                                            ▼
                                       Safety check: does this need a mentor?
                                            │
                                       ┌────┴────┐
                                       ▼         ▼
                                    Answer    "Get a mentor first"
```

The magic is not the AI. **The magic is that asking questions is now the cheapest way to
get an answer, so students actually do it — and every answer drags a real document into
the light.**

Two side effects matter more than the answers themselves:

1. **Documentation gets written, because gaps become visible.** When the agent says "I have
   no document describing the climber gear ratio," that is a bug report for your
   documentation. Teams start filling holes because the holes now announce themselves.
2. **The knowledge base becomes the source of truth instead of a person.** People are
   single points of failure. Files are not.

### What the agent preserves, hole by hole

| Hole | How the agent preserves it | What the student asks |
|------|---------------------------|----------------------|
| Code knowledge | Indexes your code *and* the decision records that explain it | "Why is the drive current limit 38?" |
| CAD knowledge | Indexes design docs, constraints, and failure history alongside CAD | "What limits the intake pivot angle?" |
| Wiring knowledge | Indexes the hardware map and CAN map as structured documents | "What CAN ID is the back-left steer motor?" |
| Autonomous knowledge | Indexes routine descriptions, starting positions, tuning notes | "What does our 3-piece auto assume about start position?" |
| Scouting knowledge | Keeps multi-season scouting data in a defined schema with field definitions | "How did 1234 do at districts last year?" |
| Team lessons | Indexes retro notes and competition logs as first-class documents | "What do we always forget to pack?" |

### A concrete before/after

**Before.** New programmer, week 2 of build season, 8:40 pm.

> Student: "Hey, how do I make the intake run?"
> Nearest person: "Uh, I think there's an IntakeSubsystem? Ask Priya."
> Priya: *graduated*
> Student: opens 14 files, finds three intake classes from three seasons, picks the wrong
> one, spends two hours, gives up.

**After.**

> Student: "How do I make the intake run?"
>
> Agent: "Your current intake code is `IntakeSubsystem.java` (2025 robot, `src/main/java/frc/robot/subsystems/IntakeSubsystem.java:41`). It exposes `runIntake(double speed)` and a factory command `intakeCommand()`.
>
> **Source:** team repo `robot-2025`, commit `a91f4c2`, indexed 2025-11-02.
> **Note:** two older intake classes exist under `archive/` — those are for the 2023 robot and use a different motor controller. Do not copy from them.
> **Confidence:** High (read directly from your team's code).
> **Safety:** Running the intake on the real robot requires the mechanism to be clear and a mentor present per your team's bench-test rule (`knowledge-base/09-competition-operations/bench-testing.md`)."

Same question. Two hours versus twenty seconds. And — importantly — the second answer told
the student what *not* to copy, which no wiki ever does.

---

## 1.5 What an AI agent absolutely does not fix

Be honest about this now, so you don't build something dangerous later.

An AI agent **cannot**:

- **Know anything you never wrote down.** It is a mirror, not a memory. If the reason for
  `0.7312` was never recorded, the agent cannot recover it. It can only tell you the reason
  is missing. (This is still valuable — but it is not magic.)
- **Judge whether a design is safe or legal.** It has no eyes, no torque wrench, and no
  copy of this season's rules in its head. Sections 3, 6, and 14 exist to keep it from
  pretending otherwise.
- **Replace hands-on teaching.** Nobody learns to crimp a wire, dial in a shooter, or read
  a match from a chat window.
- **Replace human scouting.** See Section 12. The agent summarizes what humans observed. If
  the humans didn't watch the match, the agent has nothing.
- **Be trusted at competition without review.** The three most expensive words in FRC are
  "the computer said."

> **The one-sentence version:** an AI agent converts *undocumented knowledge held by people
> who leave* into *documented knowledge that is easy to ask about* — and it converts
> *missing knowledge* into a *visible gap* instead of a silent one.

---

## 1.6 Check your understanding

Before moving on, answer these out loud. If you can't, reread the section.

1. Name the six holes knowledge leaks through. Which one is the most dangerous, and why?
2. Your team's shooter code has `kFeedForward = 0.19`. What information about that number
   will be lost in June, and what document should capture it?
3. Why does a team wiki go stale, and why might an agent go stale in exactly the same way?
   (Hint: this is a real risk — see [MAINTENANCE.md](../MAINTENANCE.md).)
4. A student asks the agent "is it safe to run the climber at full power?" What should the
   agent do, and what must it never do?

---

[← Index](../README.md) | [Next: Section 2 — Define the Agent's Jobs →](02-agent-jobs.md)
