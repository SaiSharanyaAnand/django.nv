# Source Metadata Cards

[← tools](../README.md) · Field reference: [Section 9](../../sections/09-metadata.md)

One YAML file per source, named `<id>.yaml`. Plus `rejected.yaml` holding the rejection list.

```bash
python3 ../frc-agent.py validate    # schema, license gate, required fields
python3 ../frc-agent.py score       # composites, vetoes, verdicts
```

## The files here are EXAMPLES

They describe a **fictional** team and are here to show the format and to give the tooling
something to chew on. **Delete them and write your own.** Start with your own repositories —
they are your most valuable sources, and honestly scoring your own code is the most
educational hour your team will spend in the offseason.

## Reminders

- **3 means "typical FRC repository."** Most sources are a 2 or a 3. If your average is above
  3.5 you are inflating.
- **Two evaluators**, independently, then compare.
- **Every score needs a one-sentence justification.** A bare number is unreviewable and will
  drift upward every year.
- **`license: NONE` or `UNKNOWN` means you cannot use it.** The validator enforces this.
- **`id` is permanent** once knowledge-base files cite it in their `sources:` list.
