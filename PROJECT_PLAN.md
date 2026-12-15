# Swap App — Project Plan

*Personal resume project. Started 2026-11-30.*

---

## 1. Where this came from

I asked friends my age: **"What has been the biggest problem(s) in your day-to-day life that to you has virtually no solution?"**

Raw responses (14):

1. I'm addicted to the easy dopamine, weed, scrolling everything it's bad
2. Phone addiction
3. Savin money
4. Procrastination
5. Being sober
6. Staying on top of my shi for rnnrshi (a brand/movement he's trying to make)
7. So much homework and like I hate being hungover
8. Work life balance and not just living for the weekend
9. Being easily distracted by phone, tv, etc from doing what I gotta do
10. Studying
11. Like staying motivated and imposter syndrome
12. Gettin money
13. Consistency in doing the right things
14. Not getting enough sleep

### Themes

| Theme | Responses | Count |
|---|---|---|
| Distraction / easy dopamine | 1, 2, 4, 7, 9, 10 | 6 |
| Consistency / motivation | 6, 11, 13 | 4 |
| Substances / recovery | 1, 5, 7 | 3 |
| Money | 3, 12 | 2 |
| Balance / rest | 8, 14 | 2 |

### Core insight

People know what they *should* do; the immediate reward keeps winning. This is **present bias** (behavioral economics). Existing apps (blockers, habit trackers, budgeting apps) haven't fixed it for them, which is why they said it has "virtually no solution."

---

## 2. The idea

A **solo-first habit-swap app**. Instead of blocking temptations, users choose ahead of time what they'll do *instead* (a walk, a song, breathing, working on a project), check in daily, and see their own patterns.

### Key decisions

- **Solo-first, no friends required.** Avoids the cold-start problem; the app is useful to user #1 on day one.
- **Commitment to your future self**, not to friends or money. You set the swap in a calm moment; it reminds you when the urge hits.
- **Swap, don't block.** Blockers get turned off; swaps fill the gap.
- **Growth through shareable cards** (v2), like Spotify Wrapped, not invite requirements.

### Concepts it draws on

- Economics: present bias, commitment devices, implementation intentions ("when X, I do Y"), temptation bundling (Katy Milkman), Save More Tomorrow (Thaler & Benartzi)
- Information science: onboarding design, reducing friction, persuasive technology, retention metrics

---

## 3. Before building: quick follow-up (optional, ~15 min)

Text 5–6 of the same friends:

1. "Have you tried anything for this, like an app or a trick?"
2. "Why did you stop?"
3. "If I made an app where you pick something to do instead of scrolling, would you try it?"

Use answers as design rules. Anyone who says yes goes on the launch list. Don't wait on replies to start building.

---

## 4. Version 1 spec

### Core loop

```
Onboard (60 sec) → get a swap → daily check-in (10 sec) → see patterns (day 7+) → adjust swap
```

### Screens

**1. Welcome / onboarding** (shown once)
- Q1: "What steals your time most?" Scrolling · Procrastinating · Late nights · Substances · Spending
- Q2: "What do you want more of?" Movement · Music · Calm · Focus · Creating
- Show one suggested swap from the library
- Button: "I'll try it today"
- Give a personal link, e.g. `yourapp.streamlit.app/?u=blue-river-42`: "Bookmark this or add it to your home screen. It's your login."
- Prompt: "Set a daily 9pm phone reminder now?"

**2. Today** (main screen)
- Today's swap at top
- Check-in:
  - Did you swap today? Yes / Kinda / No
  - Hours of sleep last night (slider 3–12)
  - Mood 1–5 (emoji)
  - Optional: rough screen time; "Used anything?" (private, skippable)
- Confirmation with streak: "Logged. 4 days in a row 🔥"

**3. My patterns** (unlocks after 7 check-ins)
- Swap days vs. non-swap days: average sleep and mood
- Mood over time line chart
- Streak and total check-ins

**4. Change my swap**
- Pick from the library or write your own

### Swap library (starter; aim for ~15)

| Time-stealer | Wants more | Swap |
|---|---|---|
| Scrolling | Movement | 10-min walk, phone stays home |
| Scrolling | Music | Listen to one full album side, no phone |
| Late nights | Calm | 5-min breathing + lights off by midnight |
| Procrastinating | Focus | 25-min timer, then scroll guilt-free |
| Substances | Creating | Sketch, journal, or work on your project for 20 min |
| Spending | Calm | Wait 24 hours before buying anything over $20 |

### Data

**users**: user_code, created_at, time_stealer, want_more, current_swap

**checkins**: user_code, date, swapped, sleep_hours, mood, screen_time, substances, note

**events**: user_code, event, timestamp
(`onboarding_started`, `onboarding_finished`, `viewed_patterns`, `changed_swap`)

No names or emails. Anonymous codes only, since some data is sensitive.

### Metrics to track (for the resume)

- Onboarding completion rate
- Day-1 and day-7 retention
- Swap rate (% of check-ins = Yes)
- Sleep and mood on swap days vs. non-swap days (analyze in R)

---

## 5. Tech

| Piece | Tool | Why |
|---|---|---|
| App | Streamlit (Python) | Known language, no front-end code |
| Database | Google Sheets | Free, easy to view, R reads it directly |
| Hosting | Streamlit Community Cloud | Free, deploys from GitHub |
| Code | GitHub (public repo) | Visible to recruiters |

Don't store data in local files: Streamlit Cloud wipes them on restart.

```
swap-app/
├── app.py            # screens and navigation
├── swaps.py          # swap library
├── db.py             # read/write Google Sheets
└── requirements.txt  # streamlit, pandas, st-gsheets-connection
```

```bash
pip install streamlit pandas st-gsheets-connection
streamlit run app.py
```

**Known limitation:** Streamlit can't send push notifications. v1 workaround: ask users to set a phone alarm. v2: email or text reminders.

---

## 6. Build order

| Step | Build | Done when |
|---|---|---|
| 1 | Onboarding + swap library | Answer 2 questions, see a swap |
| 2 | Save users to Google Sheets + personal link | Close browser, reopen link, still "you" |
| 3 | Today screen + check-in | Check-ins appear in the sheet |
| 4 | Deploy to Streamlit Cloud | Friends can open it on their phones |
| 5 | Patterns screen | 7+ check-ins show a comparison |
| 6 | Events logging | Can calculate retention |

**Launch after step 4.**

### Timeline

| Weeks | Goal |
|---|---|
| 1–2 | Follow-up texts, Figma sketches |
| 3–5 | Build steps 1–4 |
| 6 | Launch to friends and their friends |
| 7–9 | Collect data, fix confusing parts, add patterns |
| 10 | Analyze in R, write case study, update resume |

### Version 2 ideas

- Shareable monthly card ("11 hours reclaimed, 18 nights of good sleep, top swap: evening walks")
- Email/text reminders
- Optional friend features

---

## 7. Resume bullet template

Fill in real numbers after launch.

> **[App Name]** — Founder & Developer | Python, Streamlit, R, Figma
> - Interviewed 14 students to identify core daily struggles; found most stemmed from present bias (immediate rewards beating long-term goals)
> - Designed and launched a habit-swap web app applying behavioral economics (implementation intentions, commitment to future self)
> - Grew to **[X] users** through shareable progress cards; **[Y]%** still active after 7 days
> - Analyzed **[N]** check-ins in R; users who completed swaps reported **[Z]%** better sleep

---

## Follow-up responses (2026-11-30)

Names replaced with letters, since this file may end up on GitHub.

- **Friend A:** Sets smaller goals, makes lots of to-do lists, puts things on the calendar. Says the real issue is imposter syndrome: puts a lot of pressure on themself, gets overwhelmed, then avoids everything for fear of not meeting their own expectations.
- **Friend B:** Avoids the phone for the first 30 minutes of the day and in between things (waiting for class), letting themself be bored. Feels it improved their attention span. Still hard to *start* things, but once started can work a long time. Used Opal to block socials last year but stopped. Has been "falling off" over break.
- **Friend C:** Hard to get motivated to study, and hard to focus once studying. Has set goals but talks themself out of them ("studying isn't worth it"). Uses lots of caffeine, which helps somewhat.
- **Friend D:** The only thing that helps is a routine. Schedule changes cause trouble.

### What they tell us

1. **Everyone has tried something, and the tools didn't stick.** To-do lists, calendars, goals and a blocker app (Opal) were all tried and dropped. This supports "swap, don't block."
2. **Starting is the hard part.** B is fine once started; C talks themself out of starting; A avoids starting. Swaps should be tiny, easy starts.
3. **Routines break when schedules change.** B fell off over break; D says schedule changes cause trouble. The app should expect off days and make coming back easy.
4. **Pressure backfires.** A shuts down under their own expectations. The app shouldn't guilt people for missed days or make a broken streak feel like failure.

### Design changes for step 3

- **Forgiving streak:** show "4 of the last 7 days" instead of a streak that resets to zero. "Kinda" counts.
- **"Was today a normal day?"** in the check-in (normal / off-schedule). Gives a possible finding: do off-schedule days predict missed swaps?
- **Kind wording on misses:** "Off days happen. Tomorrow's a fresh one." Never "you broke your streak."
- **Later (v2): "Why does this matter to you?"** asked at onboarding and shown back when tempted, to counter talking yourself out of it (C).

---

## Progress

**2026-11-30**
- ✅ Build steps 1–2 done: onboarding, swap library (`swaps.py`, personalized), personal link login (`?u=code`)
- ✅ Data saves locally to `data/` via `db.py` (switch to Google Sheets before deploy)
- ✅ App runs: `streamlit run app.py` (or `python3 -m streamlit run app.py`)

**2026-12-08**
- ✅ Build step 3 done: daily check-in on the Today screen (swapped Yes/Kinda/No, sleep, mood faces, normal/off-schedule day; optional screen time and "used anything?")
- ✅ Saves to `data/checkins.csv`, one row per user per day; checking in again the same day replaces it ("Edit today's check-in")
- ✅ Forgiving count: "X of 7" days swapped in the last week (Kinda counts), kind wording on misses
- ✅ Logs a `checked_in` event on every save (for retention later)

## Next step

**Build step 4: deploy.** Switch the inside of `db.py` from CSV files to Google Sheets (users, events, checkins tabs; keep the function names the same), put the code on GitHub (public repo, `data/` stays out via `.gitignore`), and deploy on Streamlit Community Cloud with the Sheets credentials in `st.secrets`. Done when friends can open it on their phones and their check-ins show up in the sheet.

To pick up: open this folder in Claude and say "read PROJECT_PLAN.md and build step 4."
