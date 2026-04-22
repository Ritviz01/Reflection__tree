# Write-Up: Design Rationale — The Daily Reflection Tree

## Why These Questions

The hardest constraint in this assignment is also the most revealing: *no free text*. Fixed options force you to understand the spectrum well enough to pre-populate it honestly. An option that "obviously" points toward the good pole isn't an option — it's a hint. Every option in this tree was tested against one criterion: would a real person, at 7pm, choose it without feeling judged for doing so?

### Axis 1 — Locus

The opening question deliberately avoids asking "how was your day?" — which invites a narrative — in favour of a weather metaphor. This does two things: it lowers the psychological cost of admitting difficulty (saying "Stormy" is easier than saying "terrible"), and it forces a felt-sense rather than an analytical answer. Rotter's locus of control scale works by asking people to choose between paired statements that feel equally defensible. I borrowed that design logic: options like *"I got lucky"* and *"I adapted on the fly"* are both honest, but they signal different things about where the person locates control.

The follow-up on the LOW branch ("What was your first instinct?") is where the tree's key insight lives. The option *"Look for who or what caused this"* isn't wrong — attribution is healthy. But choosing it, versus *"Find the one thing I could still control"*, reveals whether agency is the first lens or the last resort. Dweck's growth mindset work suggests this is learned, not fixed — which is why the reflection doesn't moralize. It simply names the orientation and gestures toward tomorrow.

### Axis 2 — Orientation

Campbell et al.'s entitlement research is counterintuitive: entitled people don't feel entitled. They feel *correctly calibrated*. The design challenge is surfacing entitlement without triggering defensiveness. The opening question — *"Which sentence is closest to what you were mostly tracking?"* — uses present-tense tracking, not evaluation. It asks what the person was *noticing*, not what they *valued*. This sidesteps self-presentation bias enough to get an honest answer.

The options on the entitlement branch include *"I asked directly for what I needed"* as a path toward the contribution reflection rather than the entitlement one. This is a deliberate design choice: direct communication about needs is not entitlement. The tree rewards honesty here by routing that answer to a growth-oriented reflection, not a shaming one.

### Axis 3 — Radius

Maslow's 1969 self-transcendence paper argues that the shift from self-actualization to transcendence is not an ascent to selflessness — it's a widening of the self to include others. The axis 3 questions are designed around this: not "did you sacrifice for others?" but "who was in your frame?" The options progress from *"Mostly me"* to *"Someone outside my immediate circle"* — the widest being the customer or end user. This mirrors the Batson perspective-taking literature: genuine empathy is cognitive (imagining another's experience) before it's emotional.

The three sub-branches (self, dyad, wide) are structurally important. An employee who focused on a single colleague isn't self-centric — they may have been doing exactly what the situation needed. The dyad branch asks a finer question: *whose welfare were you tracking in that interaction?* This is where the axis actually lives.

---

## Branching Trade-offs

**Simplification:** The tree uses two main branches per axis (high/low, contribution/entitlement, self/wide) rather than four. A four-branch tree with full depth would require 60+ nodes and would take 20+ minutes to complete — making it useless as a daily tool. The trade-off is some nuance loss at the edges. The A1_Q2_HIGH branch collapses "luck" and "team" into one reflective path when they are psychologically distinct. With more time, I'd separate them.

**The soft reflection node:** `A1_R_INTERNAL_SOFT` exists because someone who said "things went well because the team came through" is not clearly internal OR external locus. They may have built a good team. They may be avoiding credit. The soft reflection holds that ambiguity rather than forcing a classification — matching the axis signal as "internal" while the text acknowledges the legitimate role of circumstance.

**Final decision node:** The summary branches on axis1 dominant (internal vs external) because locus of control is the most stable predictor of how someone will receive the reflection. A person in external-locus mode on a hard day will find a summary about contribution and radius abstract. The victim-path summary leads with agency before widening — meeting them where they are.

---

## What I'd Improve

1. **A genuinely mixed path.** The current tree forces everyone onto a binary branch at each decision. A real employee might be highly internal on locus but deeply entitlement-oriented. The summary node handles this through interpolation, but a richer cross-axis routing system would produce more precise summaries.

2. **Temporal grounding.** The questions are stateless across days. A version with memory would ask: "Last Tuesday you said the day felt Foggy. Today you said Stormy. What's changed?" That's where the real value accumulates.

3. **The Axis 3 probe node.** `A3_Q3_PROBE` (is there someone who had a harder day?) is in the tree but currently orphaned — not wired into the main flow. Given more time, I'd build it in as a secondary branch when the initial A3 signals are ambiguous.

4. **Option language testing.** Every option in this tree was written by one person in one sitting. Real option design requires testing — watching where people pause, which options feel forced, which distinctions don't land. I'd want to run 10 people through this verbally before treating the options as final.

---

*Sources consulted: Rotter (1954) internal-external locus of control scale; Dweck (2006) Mindset; Campbell, Bonacci, Shelton et al. (2004) psychological entitlement; Organ (1988) organisational citizenship behaviour; Maslow (1969) theory of metamotivation; Batson (2011) altruism in humans.*
