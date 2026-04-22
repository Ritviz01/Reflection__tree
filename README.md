# The Daily Reflection Tree
### DT Fellowship Assignment — Deterministic Reflection Agent

A fully deterministic end-of-day reflection tool. No LLM at runtime. Same answers → same path → same reflection, every time.

---

## Repository Structure

```
/tree/
  reflection-tree.json    ← The decision tree (Part A — core deliverable)
  tree-diagram.md         ← Mermaid flowchart of all branches
/agent/
  agent.py                ← CLI agent that walks the tree (Part B — bonus)
/transcripts/
  persona-1-victim.md     ← Sample run: external locus / entitlement / self-centric
  persona-2-victor.md     ← Sample run: internal locus / contribution / altrocentric
write-up.md               ← Design rationale (max 2 pages)
README.md                 ← This file
```

---

## How to Read the Tree

The tree lives in `/tree/reflection-tree.json`. It is a list of **nodes**, each with:

| Field | Purpose |
|-------|---------|
| `id` | Unique node identifier |
| `parentId` | Which node this descends from structurally |
| `type` | Behaviour: `start`, `question`, `decision`, `reflection`, `bridge`, `summary`, `end` |
| `text` | What the employee sees. `{NODE_ID.answer}` placeholders are replaced at runtime. |
| `options` | Fixed choices shown to the employee (empty for non-interactive nodes) |
| `routes` | Branching rules: `when` (list of option strings → `goto`) or `condition` (signal comparison) |
| `signal` | What this node tallies in state: e.g. `axis1:internal` |
| `next` | Default next node if routes don't apply |

### Tracing a path manually

1. Start at node `id: "START"`
2. Follow `next` for auto-advance nodes (start, bridge, reflection, end)
3. At `question` nodes: find which `routes[].when` list contains the chosen option → follow its `goto`
4. At `decision` nodes: evaluate `routes[].condition` top-to-bottom, take the first match
5. Continue until you reach `type: "end"`

### Signal accumulation

Every `question` and `reflection` node with a non-null `signal` field increments a counter:

```
"axis1:internal" → state.signals["axis1:internal"] += 1
"axis2:entitlement" → state.signals["axis2:entitlement"] += 1
```

The final decision node (`A3_D_FINAL`) compares `axis1:internal` vs `axis1:external` to route to either `SUMMARY_VICTOR` or `SUMMARY_VICTIM`.

---

## How to Run the Agent

**Requirements:** Python 3.7+ (standard library only — no pip installs needed)

```bash
# From the repo root:
python3 agent/agent.py
```

The agent will:
1. Load `tree/reflection-tree.json`
2. Walk you through the session interactively
3. Print a personalised summary at the end based on your path

**Tip:** Run it twice with different answers to see how the branching changes.

---

## The Three Axes

| Axis | Spectrum | Psychology |
|------|----------|------------|
| 1 — Locus | Victim ↔ Victor | Rotter (1954) Locus of Control; Dweck (2006) Growth Mindset |
| 2 — Orientation | Entitlement ↔ Contribution | Campbell et al. (2004) Psychological Entitlement; Organ (1988) OCB |
| 3 — Radius | Self-Centric ↔ Altrocentric | Maslow (1969) Self-Transcendence; Batson (2011) Perspective-Taking |

---

## Node Count

| Type | Count |
|------|-------|
| start | 1 |
| question | 10 |
| decision | 4 |
| reflection | 8 |
| bridge | 2 |
| summary | 2 |
| end | 1 |
| **Total** | **28** |

All 3 axes covered in sequence. Every path reaches END. No dead ends.

---

## Design Principles

1. **No free text.** Every question has 3–5 fixed options.
2. **No moralizing.** Reflections reframe, they don't grade.
3. **Deterministic.** Same answers → same path, always.
4. **No LLM at runtime.** The agent is pure Python with no external calls.
5. **Interpolation, not generation.** Summary text is template-filled, not AI-written.
