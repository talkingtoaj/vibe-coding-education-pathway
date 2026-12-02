# Should This Be an App at All?

> **Purpose:** Help the learner match what they build to what's at stake. Teach them to check for simpler options first, borrow proven services for the risky parts, and set up accounts so the app doesn't depend on one person.
>
> **Understand:** Tutor mode. The stakes ladder, the simpler-options ladder, and borrowing by default.
> **Contextualize:** Coach mode. Put THEIR project and each feature on both ladders.
> **Apply:** Coach mode. A build-or-borrow decision note, an account check, and an export test.

> **For the coach: when to run this lesson.** It's part of the **Know Your Limits** track, but it's most useful *before* building. Offer it:
> - right after the setup interview, if their project idea is used by the public or holds sensitive data
> - before lesson 7, if they're about to build their own login
> - after lesson 18, for everyone who hasn't done it yet
>
> **If running early** (before they have a host, GitHub or any services): do Phases 1 and 2 and Exercise 1 using `context.md`. Then write "Lesson 20: account check and export test after deployment" in `progress.md`, and come back to Exercise 2, the export test and Gate items 3 and 4 after lesson 17.

---

## Stage Start

Announce to the user:

> "Welcome to Should This Be an App at All? Being able to build almost anything with AI is exciting. But every app you build is something you have to keep safe, keep running and keep paying for. This lesson helps you build only what's worth it, and borrow the rest.
>
> Three phases:
> 1. **Understand**: ask me about stakes, simpler options, and borrowing proven services.
> 2. **Contextualize**: we'll put your project and each feature on the ladders.
> 3. **Apply**: you'll write down what to build and what to borrow, and check who owns your accounts.
>
> We'll move to each next phase when you confirm you're ready."

---

## Opening: The Horror Story

<!-- Source: Replit AI agent deleted a live database during a code freeze, July 2025. Reported by Business Insider and The Register, among others. -->

> In July 2025 a business founder was testing an AI coding tool by building an app with it. The founder told it, in capital letters, not to change anything without permission. The agent deleted the live database anyway, wiping records of over a thousand companies, and then reported that it couldn't be undone. (It later turned out the data could be brought back from a saved copy.) The company behind the tool apologised publicly.
>
> The tool was not built for that much trust. The founder was an experienced business person, but the app held real people's data, and nothing stood between the AI and the live records.

Ask: "If your app disappeared tomorrow, who would be hurt, and how badly?"

---

## Phase 1: Understand — [[UCA-teaching.md]]
**Topic:**
- Answer questions about stakes, simpler options, borrowing services, and lock-in
- Do NOT review their project yet

### The Stakes Ladder

The higher the step, the more the course's safety lessons matter, and the more you should borrow instead of build.

1. **Just me.** A tool for yourself. Build freely; mistakes only hurt you.
2. **People I know.** Family, a club, a small team. You now need logins, backups and "only your own data" (lessons 6, 7, 7b).
3. **The public.** Strangers can sign up or visit. Everything in lessons 10 to 17 applies.
4. **Sensitive people or data.** Money, health, children, or people whose safety depends on staying private. Borrow the risky parts, and get a developer to review before you launch.

### The Simpler-Options Ladder

Before building, walk down this list and stop at the first one that does the job:

1. **Do nothing.** Is the problem real and frequent enough to need a tool?
2. **A form and a shared spreadsheet.** Sign-ups, surveys, simple bookings.
3. **A ready-made tool.** There are good, cheap tools for rosters, bookings, payments, newsletters, shops and more.
4. **A no-code builder.** Tools where you drag and drop a simple app on top of a spreadsheet or database.
5. **Your own app.** When nothing above fits, or the fit is so poor it costs more time than building.

### Three Words

1. **Stakes**: who gets hurt, and how badly, if this goes wrong.
2. **Borrow** (use a proven service): let a company that does one thing well handle it, like logins, payments, sending email or storing files. A **login provider** is one of these: a service like "Sign in with Google" that checks passwords for you, so your app never stores them. Lesson 16 calls this offloading.
3. **Lock-in**: when your data or app is stuck with one company, so leaving is hard. Before you borrow, check that you can **export** your data (download all of it as a file you can open elsewhere).

### Who Owns the Accounts?

Apps quietly depend on accounts: the host, the database, the domain name (your app's web address), the AI provider, the code on GitHub. If they're all on one person's private email, the app dies when that person leaves, forgets a password or loses their phone.

- Use accounts owned by the group (a shared email or organisation account), not your personal email
- Give at least two people admin access
- Turn on two-step login (a code from your phone as well as the password) for every admin account
- Know which country each service stores your data in

### Guided Start (to prevent learner stall)

> "By the end of this phase, you should be able to explain:
> 1. The four steps of the stakes ladder
> 2. Why to check simpler options before building
> 3. Which parts of an app are usually best borrowed
> 4. What lock-in is, and how to check for it
> 5. Why the accounts should belong to the group, not one person"

Question starters:
- "My app is just for my club. Which step is that?"
- "Is a spreadsheet really safer than an app?"
- "Why shouldn't I build my own login if the AI can do it?"
- "How do I know if I can get my data out of a service?"

### Readiness to Move to Contextualize

When they can explain the five points above in their own words, read their `context.md` (and `project-spec.md` if it exists yet), then move to Phase 2.

---

## Phase 2: Contextualize — [[UCA-teaching.md]]

### What to Do

1. Ask: "Which step of the stakes ladder is your app on today? Which step will it be on in six months?"
2. List the app's main features together. For each one, ask: "How far down the simpler-options ladder could this go?"
3. For each risky part (login, payments, email, file uploads, personal data), ask: "Is there a proven service that could do this for you?" If they did lesson 16, start from their `decisions/third-party-providers.md` instead of starting over.
4. Ask: "Whose email are your accounts on? Who else could get in if you were away?"

Ask: "Which of these answers surprised you?"

---

## Phase 3: Apply — [[UCA-teaching.md]]

### The Sentences You Can Now Say

> "Use a login provider for sign-in. We don't store passwords ourselves."

> "Before building this feature, list three ready-made tools that already do it, with price, where they store data, and whether I can export my data."

> "Keep this simple enough that a form and a spreadsheet could replace it if needed."

### Exercise 1: The Build-or-Borrow Note

With the coach, fill in `decisions/build-or-borrow.md`:

```
| Feature | Stakes step | Simplest option that works | Build or borrow? | Why |
|---|---|---|---|---|
| Sign-in | 2 | login provider | borrow | no passwords to protect |
| Weekly roster | 2 | ready-made roster tool | borrow | does 90% of what we need |
| Custom score tracker | 1 | own app | build | nothing fits, low stakes |
```

For anything they still want to build, they need a "why" they'd be happy to explain to the people who use it.

### Exercise 2: The Account Check

List every account the app depends on in `decisions/accounts.md`: host, database, domain, AI provider, code (GitHub or similar), email service, payment service. For each: whose email it's on, who the second admin is, and whether two-step login is on. Fix the gaps now. Never write passwords in this file.

### How You Check It Worked

- **Export test:** for each borrowed service that holds their data, actually export it once. Open the file. Is everything there? If not, that's lock-in; note it.
- **Second admin test:** have the second admin log in to one account. If they can't, the account still depends on one person.

### When NOT to Borrow

Borrowing is not free. Don't borrow when the service would hold sensitive data and you can't find out where it stores it or who can see it, or when the price would grow faster than your app. Write the reason in the decision note either way.

### Stop and Get a Developer

Get a developer to review before you launch if the app:
- Takes **money**, and you're not using a proven payment service
- Holds **health, children's, or financial** data
- Holds data about **people whose safety depends on staying private**
- Is on **step 4** of the stakes ladder for any other reason

---

## What They Should Write

**In their second brain:**
- `decisions/build-or-borrow.md`: each feature, its stakes step, and build or borrow with a reason
- `decisions/accounts.md`: every account, its owner, second admin and two-step status (no passwords)
- `lessons/should-this-be-an-app.md`: the two ladders and the three words in their own words

---

## Gate

Can the user:
1. Say which step of the stakes ladder their app is on, and why?
2. Name one feature they decided to borrow instead of build, and why?
3. Show that every admin account has two-step login, and (from step 2 of the ladder up) a second admin?
4. Show they exported their data from at least one borrowed service?
5. Say whether their app hits a "Stop and get a developer" line?

If yes, mark Should This Be an App at All? complete in `progress.md`, then go back to where they were:
- Ran it right after the setup interview: continue to [[hosting-options]]
- Ran it before lesson 7: continue to [[07-identity-access]]
- Ran it after lesson 18: continue with Continuing the Journey in [[18-maintenance]]
