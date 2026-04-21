# Daily Reflection Tree (Advanced)

## Run
```bash
cd agent
python main.py
```

## Features
- Deterministic (no LLM at runtime)
- Tree-driven branching
- Signal-based state (axis tallies)
- Interpolated reflections and summary

## Axes
1. Locus (internal vs external)
2. Orientation (contribution vs entitlement)
3. Radius (self vs altro)

## Structure
- /tree: data + diagram
- /agent: CLI runner
- /transcripts: sample runs
- write-up.md: design rationale
