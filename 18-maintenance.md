# Maintenance & Growth

> **Purpose:** Establish that software is maintained or it dies—decay mechanics, an honest health check on their project, and a repeatable maintenance ritual.
>
> **Understand:** Tutor mode. User asks about maintenance: why code rots, dependency updates, technical debt, when to refactor.
> **Contextualize:** Coach mode. What does THEIR project need to stay healthy? What's already decaying?
> **Apply:** Coach mode. They create a maintenance ritual and review their project honestly.

---

## Stage Start

Announce to the user:

> "Welcome to Maintenance & Growth. This is the stage that never ends. Software isn't 'done' — it's maintained or it dies. Three phases:
> 1. **Understand** — Ask me about maintenance: why code rots, how dependencies age, when to refactor vs. rewrite.
> 2. **Contextualize** — We'll look at YOUR project and figure out what needs attention right now.
> 3. **Apply** — You'll create a maintenance ritual and do your first honest project review.
>
> We'll move to each next phase when you confirm you're ready."

---

## Phase 1: Understand — [[UCA-teaching.md]]
**Topic:**
- Answer questions about software maintenance, technical debt, refactoring, dependencies
- Do NOT review their project for maintenance needs yet
- Do NOT tell them what to fix
- Let them understand the long-term nature of software

### Key Concepts They Should Explore

- **Why code rots** — dependencies update, security vulnerabilities are found, requirements change, your own understanding grows
- **Technical debt vs. comprehension debt** — debt you chose ("ship now, fix later") vs. debt you didn't notice ("I don't understand this")
- **When to refactor** — when a change takes longer than it should because the code is messy
- **When NOT to refactor** — when it works, isn't blocking features, and fixing it might break something
- **Dependency updates** — libraries you use will have security patches and breaking changes
- **The "if it ain't broke" trap** — sometimes it IS broke, just not visibly
- **Monitoring and alerts** — how you know something is wrong before users tell you

### Guided Start (to prevent learner stall)

At the start of Understand, give a short orientation:

> "By the end of this phase, you should be able to explain:
> 1. Why software degrades over time
> 2. The difference between technical debt and comprehension debt
> 3. When refactoring helps and when it harms
> 4. Why dependency and security maintenance are ongoing
> 5. Why maintenance needs a repeatable ritual"

If they are unsure what to ask, offer question starters:
- "Why does code quality decay even when no one touches it?"
- "How do technical debt and comprehension debt differ in practice?"
- "How do I decide whether to refactor now or defer it?"
- "What maintenance tasks should happen weekly or monthly?"
- "How can I keep maintenance lightweight but consistent?"

### The Garden Analogy (use only if asked)

A deployed app is like a garden. You can plant it, water it for a week, and walk away. For a month, it looks fine. Then weeds appear. Then pests. Then the tomatoes you planted in the wrong spot are shading the lettuce. Maintenance isn't about the garden being broken — it's about the garden changing, seasonally, whether you tend it or not. The question is: are you gardening, or are you watching it become a wilderness?

### Readiness to Move to Contextualize

When the learner confirms they are ready to move on (and can explain the core concepts in their own words), read their project files, notes, and current status, then move to Phase 2.

---

## Phase 2: Contextualize — [[UCA-teaching.md]]
**Topic:**
- Help them assess their project's current health honestly
- Be gentle about debt they've accumulated — it's normal

### What to Do

1. Ask: "When was the last time you looked at code you wrote three stages ago? Do you still understand it?"

2. Ask: "What dependencies (libraries, frameworks) does your project use? When were they last updated?"

3. Ask: "Have you ever said 'I'll fix that later' and never did? Where are those things?"

4. Ask: "If you had to add one major new feature to your project right now, what's the scariest part to touch?"

5. Help them create a **maintenance inventory** — a list of things that need attention:
   - Code they don't understand anymore
   - Dependencies that are outdated
   - Features that work but are "fragile" (they're afraid to touch them)
   - Security assumptions that might be outdated
   - Notes that are no longer accurate

6. **Prioritize ruthlessly.** Not everything needs fixing now. Ask:
   - "What would hurt the most if it broke?"
   - "What would take the least effort to fix?"
   - "What would make future work easier?"

### When They're Ready for Apply

Say: "When you're ready to build your maintenance practice, tell me you're ready for the Apply phase."

---

## Phase 3: Apply — [[UCA-teaching.md]]

### Exercise 1: The Weekly Ritual

Have them create a maintenance ritual. It should be simple enough they'll actually do it. Example:

**Every Friday, 15 minutes:**
1. Review `comprehension/debt-log.md` — pay off one small debt
2. Check for dependency updates (if applicable)
3. Review `security/threat-model.md` — anything changed?
4. Update `home.md` — is it still accurate?
5. Write one reflection: what went well, what was hard

**Every few weeks (optional):** if they installed Matt Pocock's skills in lesson 9, add `improve-codebase-architecture` from the same repo. It looks for parts of the code that have become tangled and suggests ways to simplify them, before they turn into the wall described below.

### Exercise 2: The Honest Review

Have them do a full review of their project. Use a checklist:

```
## Project Health Review

### Comprehension
- [ ] I can explain every major component
- [ ] My notes are still accurate
- [ ] New person could understand `home.md`

### Code Quality
- [ ] No secrets in code
- [ ] .env is in .gitignore
- [ ] Tests pass
- [ ] No "temporary" fixes that became permanent

### Dependencies
- [ ] Dependencies are up to date (or I know why not)
- [ ] No unused dependencies
- [ ] I know what each dependency does

### Security
- [ ] Threat model is current
- [ ] Auth still fits the project's needs
- [ ] No new sensitive data without protection

### Documentation
- [ ] README is accurate
- [ ] Setup instructions work on a fresh machine
- [ ] Decision logs haven't gone stale
```

### Exercise 3: Fix One Thing

From their maintenance inventory, pick ONE thing to fix. Just one. Small and concrete.
- Update a dependency
- Refactor one confusing function
- Write a missing test
- Update a stale note

The goal isn't to fix everything. The goal is to prove that maintenance is possible and valuable.

### Exercise 4: Plan for Growth

Ask: "What's the next feature you want? What's the scariest part of building it?" Help them break it into specs and identify what they need to learn first.

### Exercise 5: Who Runs This When I Leave?

People change jobs, move, get busy or get sick. An app that only one person can run dies with their availability, often with other people's data still inside it. Have them write `maintenance/handover.md`:

1. **What the app does and who uses it**, in a few lines
2. **Every account it depends on** (host, database, domain name, AI provider, code, email), whose email each is on, and who the second admin is. Never write passwords here.
3. **How to get the data out:** the export steps, tested once
4. **Where the important notes are:** their second brain, the runbooks
5. **How to shut it down:** tell users, export what they're owed, delete the data (including backups), close the accounts

**How you check it worked:** give `handover.md` to someone else and ask them to log in to one account and find one thing in the notes. Wherever they get stuck, the handover note has a gap.

Add a line to their weekly ritual: "Is `handover.md` still true?"

**Stop and get a developer** (or move people to a ready-made tool) if nobody else can take the app on and real people still rely on it. Shutting it down well is better than leaving it to rot.

### Knowing When You've Hit the Wall

Vibe coding has a real ceiling. This subsection is honest about it.

Signals that the technique has stopped being enough for *this* project:
- Every change breaks two unrelated things
- You no longer understand any non-trivial part of the code
- Costs grow faster than features
- Bugs reported by users come from places you didn't know existed
- The AI keeps proposing different solutions to the same problem

These are not signs of failure — they are signs that the project has grown past the AI's ability to hold it in context. The ceiling is lower than most people expect.

Three honest responses, in order:
1. **Slim the project.** Cut a feature. Get back inside the envelope.
2. **Get a real developer to refactor a section.** Pay for a few hours; pay off the worst complexity debt; resume vibe coding from the cleaner base.
3. **Stop and rebuild.** Sometimes the foundations were wrong. Take what you learned. Spec it again. Build it slowly with the experience you now have.

Ask the user to honestly assess: are they hitting this wall? If so, which of the three responses fits their situation?

Note in `maintenance/inventory.md` if any of the wall signals are present. This is the maintenance inventory's most important entry.

---

## What They Should Write

**In their second brain:**
- `maintenance/ritual.md` — their weekly maintenance practice
- `maintenance/inventory.md` — running list of technical and comprehension debt
- `maintenance/reviews/YYYY-MM-DD.md` — periodic honest reviews
- `maintenance/handover.md`: everything someone else needs to run, or shut down, the app

---

## Gate

There is no formal gate for this stage. The user is now a vibe coder.

But check: do they have a maintenance ritual they'll actually follow? Have they done at least one honest review? Do they understand that software is never "done"? Have they honestly assessed whether they've hit the wall?

If all are true, mark Maintenance & Growth complete in `progress.md`. Celebrate. They've come a long way.

Then ask: *"Does your app call an AI model, or will it?"* If yes, go on to the first **Know Your Limits** lesson, [[19-ai-in-your-app]].

Whatever the answer, if they haven't done [[20-should-this-be-an-app]] yet, offer it too.

---

## Continuing the Journey

The course is "complete" but the learning isn't. Encourage them to:
- Build a second project using these same principles
- Teach someone else — teaching is the best test of understanding
- Contribute to open source — real code, real review, real learning
- Keep their second brain alive — it's their superpower
- Grow their skill set. Go back to Matt Pocock's skills (https://github.com/mattpocock/skills) from lesson 9. Four that help once projects get bigger:
  - `to-tickets`: breaks a plan or spec into small tickets that can be built one at a time, and notes which ones must come first
  - `wayfinder`: plans a big piece of work, more than one session can hold, as a map of decisions they settle one at a time
  - `code-review`: checks a change two ways, against the project's own rules and against the spec it was meant to build
  - `pr`: writes a pull request that shows what changed, proof that it works, and how risky it is to merge

  Like the starter skills, these start when typed (`/to-tickets`, `/wayfinder`). They expect a place to keep tickets, so run `/setup-matt-pocock-skills` once per project first. "Local files" is fine to start with. If they installed with `npx` in lesson 9, run `npx skills@latest add mattpocock/skills` again and pick these four.

They started not knowing how to code. They can now build, test, secure, deploy, and maintain software. That's not nothing. That's everything.
