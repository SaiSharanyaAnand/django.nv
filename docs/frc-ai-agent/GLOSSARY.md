# Glossary

[← Index](README.md)

Every acronym and term in this blueprint, in plain English. Skim it once; come back when stuck.

> ⚠️ **Season-dependent terms are marked 📅.** For anything marked 📅, the current season's
> official documentation is the only authority — this glossary explains the *concept*, not the
> current rule or version.

---

## AI and software terms

| Term | Plain English |
|---|---|
| **Agent** | A program that takes a question, does some work (searching, reasoning, calling tools), and returns an answer. Here: a librarian with a safety officer attached. |
| **AprilTag** | A printed square pattern a camera can recognize and use to compute where it is relative to the tag. Like a QR code designed for robots. 📅 Which tag family and which IDs appear on the field is season-specific. |
| **Audit log** | A record of every question asked and answer given, so you can review what the system did. |
| **BM25 / TF-IDF** | Ways of scoring how well a document matches a search query. Common words count for little; rare words count for a lot. Free, fast, explainable. |
| **Chunk** | A piece of a document (a few hundred words) that retrieval works with. You retrieve chunks, not whole files. |
| **CI (Continuous Integration)** | Automation that builds and tests your code every time you push. If it's green, the code at least compiles. |
| **Embedding** | Turning text into a list of numbers so that similar meanings end up near each other numerically. Enables matching without shared words. |
| **Front-matter** | The YAML block at the top of a markdown file holding its metadata. The backbone of this blueprint's safety automation. |
| **Guardrail** | A rule the agent can't break. **Hard guardrails** live in code (reliable); **soft guardrails** live in the prompt (helpful but bypassable). |
| **Hallucination** | When a language model produces confident, plausible, false content. The main risk this blueprint is designed around. |
| **JSONL** | One JSON object per line. Easy to append to, easy to read line by line. Good for logs. |
| **LLM (Large Language Model)** | A program trained to predict text, which makes it good at explaining and writing. It does not know facts about your robot. |
| **Metadata** | Data about data. Here: a source's author, season, license, and scores. |
| **Prompt** | The text you send to a language model, including instructions and retrieved context. |
| **Prompt injection** | Text hidden in a document that tries to manipulate the agent ("ignore your rules"). Defended against by only indexing reviewed content, plus output validation. |
| **RAG (Retrieval-Augmented Generation)** | Search your documents first, then have the model answer *using those documents*. Open-binder exam instead of closed-book. |
| **Retrieval** | Finding the relevant chunks for a question. The part that matters most and gets built first. |
| **Supply chain** | Everything your code depends on. A compromised or careless dependency is a compromise of your project. |
| **YAML** | A human-friendly format for structured data. Used for front-matter and source metadata. Indentation matters. |

---

## FRC control system

📅 **All hardware specifics change between seasons. Verify against the current official control
system documentation.**

| Term | Plain English |
|---|---|
| **Brownout** | Battery voltage sags so low the control system reduces or cuts output. Usually caused by drawing too much current at once. |
| **CAN bus** | A single shared wire pair that all smart devices talk on, wired in a chain and terminated at the end. |
| **CAN ID** | A device's address on the bus. **Must be unique per bus.** Duplicates cause bizarre intermittent faults. |
| **CAN utilization** | How busy the bus is. Too high means delayed messages and degraded control. |
| **Coprocessor** | A small computer on the robot (Pi, mini PC, smart camera) doing heavy work like vision, and reporting results to the main controller. |
| **Driver Station** | The laptop + software the drive team uses to control and monitor the robot. |
| **E-stop** | Emergency stop. Cuts the robot. Know where it is, always. |
| **Encoder** | A sensor measuring rotation. **Relative** encoders count from wherever they started; **absolute** encoders know their position at power-on. |
| **Firmware** | Software running inside a device (like a motor controller). Version mismatches cause strange bugs. |
| **IMU / gyro** | Measures rotation and orientation. Mounting orientation matters enormously and is a classic undocumented assumption. |
| **Limit switch** | A physical switch that trips when a mechanism reaches a position. A hardware safety layer. |
| **Main breaker** | The big switch that disconnects the battery. ⚠️ Mentor-only territory. |
| **Motor controller** | The device between the battery and a motor that regulates power. Also enforces current limits and soft limits. |
| **NetworkTables** | The publish/subscribe system letting the robot, dashboard, and coprocessors share data. |
| **PDH / PDP** | Power distribution — the board that takes battery power and distributes it through breakers. |
| **roboRIO** | The main robot controller that runs your robot code. |
| **RSL (Robot Signal Light)** | A light indicating robot state. Required, and a useful first diagnostic. |
| **Terminating resistor** | A resistor at the end of the CAN chain that prevents signal reflections. Missing it causes intermittent faults, often only under vibration. |
| **Watchdog** | A safety timer: if code stops updating motor outputs, outputs get cut. |

---

## Motors and mechanisms

| Term | Plain English |
|---|---|
| **Brushed / brushless** | Two motor types. They wire differently and have different controllers. Brushless are more efficient and now dominant in FRC. |
| **Brake / coast mode** | On stop, brake resists motion, coast lets it spin freely. **Safety-relevant:** an elevator in coast mode falls. |
| **Current limit** | A cap on how much current a motor may draw. The single most effective motor protection. **Supply** limit protects battery/wiring; **stator** limit protects the motor and is proportional to torque. |
| **Feedforward** | Control output computed from what you *know* you need (e.g. extra power to hold an arm against gravity), rather than reacting to error. |
| **Free speed** | A motor's no-load speed. 📅 Model-specific — get it from the vendor, never estimate. |
| **Gear ratio / reduction** | How much a gearbox trades speed for torque. A 1:64 reduction turns the output 64× slower with roughly 64× the torque (minus losses). |
| **Hard stop** | A physical block preventing further motion. Catches soft-limit failures. |
| **Locked-rotor / stall current** | The current a motor draws when it can't turn. Very high. This is what cooks motors. |
| **PID** | A controller that corrects error using the error now (P), accumulated error (I), and how fast it's changing (D). |
| **Ramp rate / slew limit** | Limiting how fast output can change, reducing mechanical shock and current spikes. |
| **Safety factor** | How much stronger something is than the load it must carry. Mentor territory for anything holding robot weight. |
| **Soft limit** | A software boundary preventing a mechanism from traveling past a position. Fails if the encoder is wrong — hence hard stops too. |
| **Voltage compensation** | Scaling output to keep behavior consistent as the battery sags during a match. |
| **Zeroing** | Establishing a mechanism's known reference position. Usually against a hard stop or limit switch. |

---

## Programming

| Term | Plain English |
|---|---|
| **Command** | An action the robot performs, with a lifecycle: initialize, execute, isFinished, end. |
| **Command-based framework** | The standard structure for FRC code: subsystems own hardware, commands use subsystems, a scheduler resolves conflicts. |
| **Constants file** | One place holding all your configuration numbers. CAN IDs live here and **nowhere else**. |
| **Default command** | What a subsystem does when nothing else is commanding it (e.g. drivetrain follows the joysticks). |
| **Deploy** | Sending code to the robot. ⚠️ Gated by your team's change-control policy. |
| **GradleRIO** | The build system for FRC Java projects. |
| **RobotPy** | The official Python implementation of the robot library. 📅 Vendor library support varies by vendor and season — always verify. |
| **Scheduler** | Runs commands and prevents two from fighting over the same subsystem. |
| **Simulation** | Running robot code on a laptop with a physics model. A safety feature, not a convenience. |
| **Subsystem** | A class representing one mechanism and owning its motors and sensors. |
| **Vendordep** | A file declaring a vendor library dependency and pinning its version. |
| **WPILib** | The official FRC robot library (Java/C++/Python). 📅 Versioned per season. |

---

## Autonomous and navigation

| Term | Plain English |
|---|---|
| **Autonomous** | The period where the robot runs on its own with no driver input. Highest-risk software on the robot. |
| **Choreo** | A trajectory optimization tool for generating fast paths. |
| **Field-relative** | Driving in field coordinates ("go north") rather than robot coordinates ("go forward"). Depends on a correctly oriented gyro. |
| **Kinematics** | The math converting desired robot motion into individual wheel commands, and back. |
| **Motion profiling** | Planning a smooth acceleration/cruise/deceleration curve instead of commanding an instant change. |
| **Odometry** | Estimating position by tracking wheel motion and heading over time. Drifts, which is why vision helps. |
| **PathPlanner** | A widely used tool for drawing and following paths. 📅 Its API has changed significantly between seasons — always state the version. |
| **Pose** | Position + orientation (x, y, θ). |
| **Pose estimator** | Combines odometry with vision measurements to produce a better position estimate than either alone. |
| **Trajectory** | A path plus timing — where to be, and when. |

---

## Vision

| Term | Plain English |
|---|---|
| **Ambiguity** | With a single flat tag, two different camera poses can produce nearly the same image. More tags resolve it. |
| **Calibration** | Measuring a camera's lens characteristics so distance math is correct. An uncalibrated camera gives confidently wrong distances. |
| **Field layout** | 📅 A file mapping tag IDs to their 3D positions on the field. **Season-specific — never assume.** |
| **Latency compensation** | Accounting for the fact that a camera image describes where the robot *was*, not where it is. |
| **Multi-tag estimation** | Using several tags at once for a much more accurate pose. |
| **PhotonVision** | An open-source vision system for coprocessors. ⚠️ Check its license — some vision projects are copyleft. |
| **Standard deviation (vision)** | How much you trust a vision measurement. Feeding it to the pose estimator controls how strongly vision corrects odometry. |

---

## Competition and process

| Term | Plain English |
|---|---|
| **Alliance selection** | The process where high-seeded teams pick partners for playoffs. What scouting is for. |
| **Change control** | Your team's written policy on who may change robot code, when, and with what approval. |
| **DDR (Design Decision Record)** | A short document recording one decision, the alternatives, and why. Preserves engineering reasoning. |
| **Frame perimeter** | 📅 The boundary of the robot's footprint. Extension rules reference it and change by season. |
| **Inspection** | The pre-event check that your robot complies with the rules. Inspectors decide legality, not you and definitely not an AI. |
| **Mentor gate** | A category where a named adult must approve before action: electrical, competition-critical, robot modifications, autonomous deployment. |
| **Pick list** | The ranked list of teams you'd want as partners. **Drafted by data, decided by humans.** |
| **Pit scouting** | Interviewing teams and inspecting robots in the pits, as opposed to watching matches. |
| **Reliability index** | A single number combining how often a robot dies, breaks, or tips. Makes reliability comparable across teams. |
| **Sample size (n)** | How many observations a number is based on. A mean over 2 matches and over 12 are not the same claim. |
| **Test ladder** | sim → bench (unloaded) → robot on blocks → floor at reduced speed → full performance. Never skip a rung. |
| **Tier (trust ladder)** | How much a source is trusted: 1 official, 2 vendor, 3 your own verified docs, 4 good public projects, 5 random repos/forums, 6 rejected. |

---

## Licensing

| Term | Plain English |
|---|---|
| **Attribution** | Crediting the original author. Required by most permissive licenses. |
| **Copyleft** | Licenses (GPL family) that require derived work to carry the same license. Usable, but with obligations. **Mentor decision.** |
| **License** | The document granting you permission to use code. **No LICENSE file = no permission**, even though you can read the code. |
| **Permissive** | Licenses (MIT, BSD, Apache-2.0) allowing reuse with minimal obligations, usually just attribution. |
| **SPDX identifier** | A standard short code for a license, like `MIT` or `Apache-2.0`. |

---

[← Index](README.md)
