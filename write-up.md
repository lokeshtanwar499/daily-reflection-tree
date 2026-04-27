# Write-Up: Design Rationale
## Daily Reflection Tree — DeepThought Fellowship Assignment

---

## Why These Questions

The hardest constraint in this assignment is also the most revealing: **fixed options only**. Free text lets someone write whatever makes them feel good. Fixed options force a choice — and the act of choosing *is the reflection*.

Each question was designed around one principle: **the option you instinctively avoid tells you more than the one you pick**. Someone who finds option B ("I waited for someone to step in") uncomfortable is probably not the person who needs to think about external locus. They've already seen it. The person who clicks through without hesitation is the one the question is for.

### Axis 1: Locus of Control

I grounded this in Rotter's (1954) locus of control scale, which measures the degree to which individuals believe they can influence the outcomes in their lives. Rather than asking directly ("do you have an internal or external locus?"), the questions reconstruct the *evidence* — what did you do when things went wrong? What credit do you assign yourself vs. circumstances?

The opening question uses a weather metaphor intentionally. Weather is an external frame — you don't control it. Choosing "Stormy" or "Foggy" to describe *your day* is itself a mild signal of external framing. It's not determinative, but it sets a starting branch.

Carol Dweck's growth mindset work (2006) informed the follow-up questions in this axis. The difference between "I adapted" and "I waited" maps directly onto the core growth vs. fixed distinction — not in terms of talent, but in terms of agency over process.

### Axis 2: Contribution vs Entitlement

Campbell et al.'s (2004) psychological entitlement scale describes entitlement as a stable belief that one deserves more than others, independent of merit. The dangerous thing about entitlement is that it's invisible to the person holding it — it feels like a reasonable accounting of fairness.

So the questions don't ask "are you entitled?" They ask about the *direction of attention*: were you thinking about what they needed, or what they thought of you? The Organizational Citizenship Behavior literature (Organ, 1988) frames discretionary effort — effort that exceeds formal role requirements — as the distinguishing mark of contribution orientation. The question about doing something "outside your lane" is a direct test of this.

The branching here is more forgiving than Axis 1: someone who answered entitlement-leaning questions gets a reflection that doesn't shame them, but redirects attention — "what did you give, separate from whether anyone noticed?"

### Axis 3: Radius of Concern

This axis draws most directly from Maslow's late work on self-transcendence (1969) — the insight that the healthiest human orientation involves contribution to something beyond oneself. I also drew on Batson's (2011) perspective-taking research, which distinguishes between imagining *how you would feel* in someone else's situation (which reinforces self-focus) vs. imagining *how they feel* (which produces genuine empathy).

The opening question uses a widening circle structure: just me → one person I needed something from → my team → the customer. The progression is deliberate — it mirrors Maslow's hierarchy in reverse, pulling attention outward.

---

## Branching Design: Trade-offs

### The Two-Track Structure

Every axis has two main tracks: the "healthy" pole and the "developing" pole. Questions route to different follow-ups based on where the employee landed in the opening question of each axis. This means two employees who both had "difficult" days can have meaningfully different conversations, depending on how they oriented to that difficulty.

**Trade-off accepted:** The tree does not handle "mixed" or ambiguous answers well at every node. A more sophisticated tree might have a third "middle" branch on each axis — someone who is genuinely 50/50 between internal and external locus can feel forced. I reduced this somewhat by writing options that are behaviorally specific ("I adapted when something unexpected came up") rather than attitude declarations ("I have a growth mindset"), making it easier to honestly pick one.

### The Signal Accumulation Model

Rather than routing on a single answer, the tree accumulates signals across multiple questions per axis and routes to reflections based on the *dominant* signal. This prevents one impulsive click from sending someone down an inaccurate path.

**Trade-off accepted:** The current implementation only tallies +1 per signal. A more nuanced version might weight certain signals more heavily (e.g., the closing question of each axis is probably higher-signal than the opening). This is a known limitation I would improve with more time.

### Tone: No Moralizing

The guidelines were clear — the tree guides, it doesn't grade. Every reflection node was written with this framing: "Here's what I noticed in your answers. Here's one thing worth sitting with. Not a verdict."

The reflection for Axis 2 entitlement ("when you're tallying what you deserve, it's hard to see what you're giving") is the most delicate one. The goal is to redirect attention without invalidating the legitimate feeling of being overlooked. I rewrote this reflection four times before landing on phrasing that doesn't sound like a manager lecture.

---

## What I Would Improve with More Time

1. **A "mixed" path per axis.** When signals are exactly tied, the current tree picks arbitrarily. A dedicated middle-ground reflection ("you seemed to be moving between both poles today — here's what that might mean") would improve accuracy.

2. **Inter-axis connections.** The guidelines mention the axes should *build*. Right now, the bridge nodes make this verbal ("you've looked at how you handled things — now let's look at what you gave"), but the questions don't yet *reference* earlier answers. A higher version would have Axis 2 questions include the Axis 1 signal: e.g., "You said you felt your choices mattered today. Did that sense of agency translate into anything you gave to others?" This would require more decision nodes and a richer interpolation system.

3. **More questions per axis.** The current tree has 2-3 questions per axis. A fuller version might have 4-5, with more branching at each level, producing a more personalised and less predictable path.

4. **A "come back tomorrow" feature.** The most powerful version of this tool would compare today's reflection to yesterday's — "yesterday you leaned external, today you leaned internal. What changed?" This requires persistent state storage, which is outside the assignment scope.

---

*Psychological sources: Rotter (1954), Dweck (2006), Campbell et al. (2004), Organ (1988), Maslow (1969), Batson (2011).*
