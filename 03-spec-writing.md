# Spec Writing

> **Purpose:** Teach spec writing as the skill everything else builds on—from why vague specs fail, through a spec for the user's first feature, to the angry-agent exercise.
>
> **Understand:** Tutor mode. User asks about specs, clarity, why vague descriptions fail.
> **Contextualize:** Coach mode. User writes a spec for their actual project's first feature.
> **Apply:** Coach mode. The Angry Agent exercise on that spec.

---

## Stage Start

Announce to the user:

> "Welcome to Spec Writing. This is the most important skill in the entire course. Everything else builds on it. Three phases:
> 1. **Understand** — Ask me about specs: why they matter, what makes a good one, what happens when they're bad. You drive.
> 2. **Contextualize** — We'll write a spec for YOUR project's first real feature.
> 3. **Apply** — You'll experience the 'angry agent' — finding the gaps in your own spec.
>
> We'll move to each next phase when you confirm you're ready."

---

## Phase 1: Understand — [[UCA-teaching.md]]
**Topic:**
- Answer questions about specs, specification-driven development, clarity vs. ambiguity
- Do NOT tell them "now write a spec" or "here's the format"
- Do NOT connect to their project yet
- Let them discover the pain of vague descriptions through their own questions

### Key Concepts They Should Explore

Be ready to explain:

- **Why vague descriptions create wrong results** — the AI guesses; guesses are often wrong
- **What a spec is** — a clear, complete description of what you want BEFORE code exists
- **The seven parts of a good spec** (but only if they ask about structure):
  1. User story
  2. Context and limitations
  3. What data goes in
  4. What data comes out
  5. Acceptance criteria (happy + unhappy paths)
  6. What could go wrong
  7. Non-functional requirements (performance, security, accessibility constraints)
- **Why context matters** — "I need a form" vs. "I need a form for my family of 4, offline-capable, no payment"
- **Why unhappy paths matter** — this is where security often lives

### Guided Start (to prevent learner stall)

At the start of Understand, give a short orientation:

> "By the end of this phase, you should be able to explain:
> 1. What a spec is
> 2. What a user story is
> 3. Happy path vs unhappy path
> 4. The essentials to include in a spec
> 5. What context means in a spec, with examples"

If they are unsure what to ask, offer question starters:
- "What is a spec in plain language?"
- "What is the difference between a user story and acceptance criteria?"
- "Can you show one happy-path and one unhappy-path example?"
- "What context details change implementation the most?"
- "What makes a spec specific enough for an AI to implement safely?"

### The Restaurant Analogy (use only if asked)

Think of it like ordering at a restaurant. "I'd like a sandwich" gets you something. "I'd like a toasted sourdough sandwich with roasted chicken, lettuce, tomato, and mustard, no mayo, cut diagonally" gets you exactly what you want. The chef (AI) still does the cooking — but they don't have to guess.

### Readiness to Move to Contextualize

When the learner confirms they are ready to move on (and can explain the core concepts in their own words), read their `project-spec.md` and `context.md`, then move to Phase 2.

---

## Phase 2: Contextualize — [[UCA-teaching.md]]
**Topic:**
- Help them write a spec for their project's simplest real feature
- Don't write it for them — ask guiding questions
- Push them to be specific

### What to Do

1. Ask: "What's the simplest feature of your project that you want to build first?"
2. If they don't have one yet, suggest: "Display a welcome message on the home page" or similar
3. Walk them through the seven parts, ONE AT A TIME, asking them to fill in each:
   - "Who wants this feature and why?" (user story)
   - "What should I know about your situation before I suggest how to build this?" (context/limitations)
   - "What information goes into this feature?" (data in)
   - "What comes out? What does the user see or get?" (data out)
   - "If everything goes right, what exactly happens?" (happy path acceptance criteria)
   - "What should happen if something goes wrong?" (unhappy path)
   - "What could break or be misused?" (what could go wrong)

4. For each part, push them: "It should work" is not acceptance criteria. "When I click X, Y happens within Z seconds" is.

5. Save the spec to their second brain as `specs/[feature-name].md`. Note: `project-spec.md` is a project-level document already created during setup — don't overwrite it with a feature spec. Feature specs live in `specs/`.

### Scope Discipline

> **Vibe-coder trap:** A first-time vibe coder decides to build "his own version of Notion." Three months in, his app has rough versions of pages, blocks, sidebars, and colour themes. None of them work properly. The Notion team is 600 people and has been building for ten years. Trying to clone it solo with an AI produced a half-built castle whose walls don't connect.
>
> Vibe coding has a real ceiling. AI is great at generating code; it's bad at holding a *system* together when the system gets large. A common rule of thumb: vibe coding can take a single tightly-focused product to a respectable launch; it cannot take an everything-app anywhere good.

Ask: "What is the *one* thing this app does? If you had to describe its purpose in a single sentence with no 'and's, what would the sentence be? If you can't get to one sentence, your app is too big."

Have them write a one-sentence pitch. If the sentence has 'and', they cut. They keep cutting until they have a sentence that names a single concrete goal. The seven-part spec should be for *just that*.

### When They're Ready for Apply

Say: "When you're ready to test whether your spec is truly unbreakable, tell me you're ready for the Apply phase."

---

## Phase 3: Apply — [[UCA-teaching.md]]

### The "Grill Me" Habit (before the next spec)

Before they write their next spec, have them paste this into their **implementation agent**:

```
I want to build [feature]. Before writing anything, interview me about it. Ask one question at a time, and give your recommended answer with each one. Keep going until every part is clear, including what should happen when things go wrong. Then sum up what we agreed.
```

Being questioned first finds the gaps *before* the spec. The Angry Agent below finds the gaps *after* the build. They want both.

> **For the coach:** Don't mention skills or outside skill packs yet. In lesson 9 they install `grill-me`, a pro version of this habit, and it lands better if they've already felt the value by hand.

### The Angry Agent Exercise

After their **implementation agent** implements the spec (between sessions or in a separate builder chat — not a substitute for their steering), run this counter-prompt together:

```
Here's my spec and what was built. Find the three most likely ways this could fail or confuse a user. For each one, explain what I should have specified to prevent it. Be ruthless — imagine you're a user who wants to break this.
```

This is critical. The user must see that even a "good" spec has gaps.

Save the angry agent's response to their second brain: `security/angry-agent-[feature-name].md`

Over time, they'll see patterns in what they consistently forget. Those patterns are their personal curriculum.

### The Vague Spec Test

Give the user a deliberately vague spec and ask them to improve it:

> "The app should let users save notes."

They should rewrite it with all seven parts, including at least one security-relevant "what could go wrong?"

### Security Note

Ask them: "Every spec that involves data must answer: who can see this? who can change this? Did your spec answer that?"

---

## What They Should Write

**In their second brain:** `lessons/spec-writing.md`

Prompt for them:
> "Explain why a vague spec is dangerous, using a non-coding example (like ordering food, giving directions, or planning an event). Then list the seven parts of a spec in your own words, with one example from your actual project."

---

## Gate

Can the user:
1. Explain why specs matter without using the word "requirements"?
2. Write a seven-part spec for a simple feature?
3. Identify at least three ways their spec could fail after the angry agent review?
4. Name at least one security question their spec should answer?

If yes, mark Spec Writing complete in `progress.md` and move to [[04-comprehension-debt]].
