# Daily Reflection Tree
### DeepThought Fellowship Assignment — Role Simulation

---

## What This Is

An end-of-day reflection tool built as a **fully deterministic decision tree**. No LLM at runtime. Given the same answers, you get the same path — every time.

The tree walks an employee through three psychological axes:

| Axis | Spectrum |
|------|----------|
| 1. Locus | Victim ↔ Victor |
| 2. Orientation | Entitlement ↔ Contribution |
| 3. Radius | Self-Centric ↔ Altrocentric |

---

## Repository Structure

```
/tree/
  reflection-tree.json       ← Part A: the full tree as structured data
  tree-diagram.md            ← Part A: visual Mermaid diagram of branching
/agent/
  agent.py                   ← Part B: Python CLI agent (no external deps)
/transcripts/
  persona-1-transcript.md    ← Victim / Entitled / Self-Centric path
  persona-2-transcript.md    ← Victor / Contributing / Altrocentric path
write-up.md                  ← Design rationale (max 2 pages)
README.md                    ← This file
```

---

## Part A: Reading the Tree

Open `tree/reflection-tree.json`. Each node has:

| Field | Description |
|-------|-------------|
| `id` | Unique node identifier |
| `parentId` | Parent in the tree hierarchy |
| `type` | `start`, `question`, `decision`, `reflection`, `bridge`, `summary`, `end` |
| `text` | What the employee sees. `{NodeId.answer}` and `{axis.dominant}` are interpolated. |
| `options` | For questions: fixed choices. For decisions: routing rules. |
| `target` | Explicit jump target (overrides child lookup). |
| `signal` | What this node contributes to axis signal tallies. |
| `routeOn` | For decision nodes that route on accumulated axis signal. |

**To trace a path manually:** start at `START`, follow `target` or children, evaluate `decision` nodes by matching the previous answer against the `options` routing rules.

**Tree stats:**
- Total nodes: **37**
- Question nodes: **14**
- Decision nodes: **9**
- Reflection nodes: **6**
- Bridge nodes: **2**
- Summary + Start + End: **3**
- Axes covered: All 3, in sequence
- Options per question: 4 (consistent throughout)

---

## Part B: Running the Agent

**Requirements:** Python 3.10+. No external packages needed.

```bash
# From the repo root:
python agent/agent.py

# Or with explicit tree path:
python agent/agent.py tree/reflection-tree.json

# With path trace (shows node IDs visited, useful for debugging):
python agent/agent.py --trace
```

The agent:
- Loads the tree from the JSON file (not hardcoded)
- Walks nodes deterministically
- Waits for input at `question` nodes, auto-advances at all others
- Accumulates axis signals across questions
- Interpolates reflection text with earlier answers
- Produces a personalised summary at the end

---

## Key Design Decisions

1. **Weather metaphor for the opener** — external framing signals something without leading the user.
2. **Signal accumulation, not single-answer routing** — prevents one impulsive click from sending someone down the wrong path.
3. **Reflections don't moralize** — someone on the "victim" track gets curiosity, not correction.
4. **Behavioral options, not attitude declarations** — "I adapted when something unexpected came up" is checkable; "I have a growth mindset" is not.

See `write-up.md` for full rationale.

---

## Psychological Sources

- Rotter, J.B. (1954). *Social learning and clinical psychology.*
- Dweck, C.S. (2006). *Mindset: The new psychology of success.*
- Campbell, W.K. et al. (2004). Psychological entitlement. *Journal of Personality and Social Psychology.*
- Organ, D.W. (1988). *Organizational citizenship behavior.*
- Maslow, A.H. (1969). The farther reaches of human nature. *Journal of Transpersonal Psychology.*
- Batson, C.D. (2011). *Altruism in humans.*
