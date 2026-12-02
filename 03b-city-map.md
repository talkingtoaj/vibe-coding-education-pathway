# The City Map

> **Purpose:** Give the learner a simple map of any web app: what runs where, who can see it, and where data lives. This is the picture lessons 6, 7, 7b, 12 and 13 build on. It also starts a map of THEIR app that they keep adding to through the course.
>
> **Understand:** Tutor mode. Three places (front end, back end, database) and the window between them (API).
> **Contextualize:** Coach mode. Place each part of THEIR app (built or planned) on the map.
> **Apply:** Coach mode. The builder draws their app's map; the learner checks it against the real app and writes a "boring defaults" card.

---

## Stage Start

Announce to the user:

> "Welcome to the City Map. You don't need to lay bricks to plan a city, but you do need to know the difference between a street, an office and a locked records room. Once you know that, you can tell your AI things like 'check the price in the office, not on the street', and it will build safer apps for you.
>
> Three phases:
> 1. **Understand**: ask me about the three places every web app has, and the window between them.
> 2. **Contextualize**: we'll place the parts of YOUR app on the map.
> 3. **Apply**: your builder draws a map of your app, and you check it really works that way.
>
> We'll move to each next phase when you confirm you're ready."

---

## Opening: The Horror Stories

<!-- Sources: Tea app breach, July 2025 (widely reported, e.g. 404 Media, BBC). Lovable/Supabase row-level security issue, 2025, CVE-2025-48757. -->

> In July 2025 a popular dating-safety app called Tea had a data leak. Its photo storage (a Firebase storage bucket, so a shortcut to the records room), including selfies and ID photos people sent to prove who they were, had been left open. Anyone who found the address could download them, and tens of thousands of images spread online.
>
> In 2025 a security researcher looked at apps made with a popular AI app builder. They all let the browser talk straight to the database, and more than 170 of them had missing or weak rules about who may read which records. With a little effort, a stranger could read other users' names, emails and more.
>
> In both cases the app *looked* fine on screen. The problem was in a part of the map the builder never looked at.

---

## Phase 1: Understand — [[UCA-teaching.md]]
**Topic:**
- Answer questions about front end, back end, database and API
- Do NOT look at their project yet

### The Picture

Every web app is a small town with three places:

- **The street (front end):** what runs in the user's browser or phone: buttons, pages, forms. **Everyone can see the street.** Anything on it (code, keys, prices, hidden fields) can be read and changed by anyone who knows how to look.
- **The office (back end):** code that runs on a server you control. Users can't see inside. This is where rules are checked: "is this person logged in?", "is this the right price?", "can they see this record?"
- **The records room (database):** where data is kept for the long term, in lists of records (a list of members, a list of bookings). Lesson 6 goes deeper. Only the office should hold the key.
- **The service window (API):** the counter between the street and the office. The street hands in a request; the office decides what to hand back. The office must check every request, because anyone can walk up to the window, not just your own app.

### Three Sentences This Unlocks

- "Check the price on the server, not in the browser."
- "Keep this key on the server. The browser must never see it."
- "Every request to the back end must check who is asking and what they may see."

### The Shortcut Trap (very common for vibe coders)

Some tools (Supabase, Firebase and others) let the street talk **straight to the records room**, with no office in between. This is fast and fine, *if* the records room has its own guard: rules that say who can read and change each record. In Supabase these are called **row-level security** policies; in Firebase they're **security rules**. The key the browser carries is public on purpose. **Without those rules, that public key opens everything.**

### Guided Start (to prevent learner stall)

> "By the end of this phase, you should be able to explain:
> 1. What runs on the street, and why everyone can see it
> 2. What the office does that the street can't
> 3. Why the service window must check every request
> 4. What the shortcut trap is"

Question starters:
- "If a price is in the page, why can't I trust it?"
- "Why can't I just hide the secret key in my front-end code?"
- "My app uses Supabase. Is there an office at all?"
- "What does an API actually look like when I use my app?"

### Readiness to Move to Contextualize

When they can explain the four points above in their own words, read their `project-spec.md` and any code notes, then move to Phase 2.

---

## Phase 2: Contextualize — [[UCA-teaching.md]]

### What to Do

If they haven't built anything yet, use the spec from lesson 3 and map the app they *plan* to build.

1. Ask: "Which parts of your app does the user see and click?" (the street)
2. Ask: "Which decisions must never be up to the user?" Think prices, who can see what, limits, anything to do with money or private data. (These belong in the office.)
3. Ask: "What does your app need to remember?" (the records room)
4. Ask: "Does your app use Supabase, Firebase or a similar service where the browser reads the database directly?" If yes or unsure, flag it for Apply.

Start their map in `architecture/city-map.md`:

```
STREET (front end, everyone can see): sign-up form, booking page, ...
OFFICE (back end, private): checks login, checks price, ...
RECORDS ROOM (database): members, bookings, ...
WINDOWS (API): "save a booking", "show my bookings", ...
SHORTCUTS (street talks to records room directly): none / [list]
```

Tell them: "You'll add to this map in later lessons. It's how you'll keep track of your app as it grows."

---

## Phase 3: Apply — [[UCA-teaching.md]]

### Exercise 1: Draw the Map

Have them ask their **implementation agent**:

> "Draw a simple map of my app with three areas: front end (runs in the browser), back end (runs on the server), and database. Show the requests that go between them. For each important rule (login, prices, who can see what), say where it is checked. If anything in the browser talks to the database directly, say so and show me the security rules. If you're not sure about something, say you're guessing."

### How You Check It Worked

The AI can draw a map that looks right but isn't. Check two or three arrows against the real app:

**If nothing is built yet:** write down which two or three arrows you *will* check, note "City Map check: after lesson 5" in `progress.md`, and come back to this step once something runs.

1. Open the app in Chrome or Edge (Firefox and Safari have the same thing, under slightly different names). Right-click, choose **Inspect**, then the **Network** tab. Use one feature. Each line that appears is a trip to a service window. Does it match an arrow on the map?
2. For one rule that matters (a price, a limit, "only my own bookings"), ask the builder: *"Give me a way to send a request with a changed value straight to the back end, on my own computer (never the live app), so I can see the server refuse it."* Run it. The server should say no.
3. If they use a shortcut (Supabase, Firebase): ask the builder to list every list of records in the database (Supabase calls them tables, Firebase calls them collections), and show the rule that protects each one. Any list with no rule is an open door.

Fix anything that doesn't match, then update `architecture/city-map.md`.

### Exercise 2: The Boring Defaults Card

AI builders love to add extra buildings: separate small apps that talk to each other ("microservices"), extra databases, and other add-ons. Each one is more to secure and more to break. Have them add this card to a file at the top of their **project** called `CLAUDE.md` or `AGENTS.md` (whichever their builder reads; create it if it doesn't exist yet). It holds standing rules for their builder AI. Lesson 9 adds more to it later.

```
## Boring defaults
- One app, one database, one host.
- Rules are checked on the server, never only in the browser.
- No extra services, databases or add-ons unless I can name the problem they solve.
- If the browser talks to the database directly, every list of records needs a security rule.
```

### When NOT to Add More

If the AI suggests splitting the app into several services, ask: *"What problem would that solve that I have today?"* If there isn't a clear answer, keep one app.

### Stop and Get a Developer

Get help from a developer before you ship if:
- The app takes **payments** and you can't point to where the price is checked on the server
- The browser talks **straight to a database holding private data**, and you can't confirm every table has a rule
- You can't tell from the map **where login is checked**

---

## What They Should Write

**In their second brain:**
- `architecture/city-map.md`: their app's map, checked against the real app
- `lessons/city-map.md`: street, office, records room and window in their own words, plus one thing they found that surprised them

---

## Gate

Can the user:
1. Point to one thing in their app that runs on the street, and one that runs in the office?
2. Explain why a price or permission check in the browser alone is not safe?
3. Say whether their app uses a shortcut to the database, and how it is guarded?
4. Show they checked at least two arrows on their map against the real app (or, if nothing runs yet, which arrows they will check after lesson 5)?
5. Show their boring defaults card?

If yes, mark City Map complete in `progress.md` and move to [[04-comprehension-debt]].
