# Swap 🔁

**Pick what you'll do *instead*, before the urge hits.**

Swap is a habit-change web app for college students. Blockers try to stop a bad habit. Swap has you choose a small, specific replacement ahead of time instead, like a 10-minute walk in place of scrolling. Then you check in once a day to see how it's going.

> **Status:** working prototype that runs locally. Next step: deploy on Streamlit Community Cloud.

<!-- Add screenshots to a screenshots/ folder with these names and they'll show up here -->
| Onboarding | Today's swap | Daily check-in |
|---|---|---|
| ![Onboarding](screenshots/onboarding.png) | ![Today's swap](screenshots/today.png) | ![Check-in](screenshots/checkin.png) |

---

## Why I built it

I asked 14 college students one question: *"What has been the biggest problem in your day-to-day life that, to you, has virtually no solution?"*

| Theme | Students |
|---|---|
| Distraction and "easy dopamine" (phone, TV, procrastination) | 6 |
| Consistency and motivation | 4 |
| Substances and recovery | 3 |
| Money | 2 |
| Balance and rest | 2 |

*Some answers fit more than one theme.*

**The core insight:** people already know what they *should* do, but the immediate reward keeps winning. Economists call this **present bias**. Every student I followed up with had already tried something (to-do lists, calendars, goals, a blocker app) and dropped it.

Full findings are in [RESEARCH.md](RESEARCH.md).

## How it works

1. **Onboarding (about 60 seconds).** Two questions, *"What steals your time most?"* and *"What do you want more of?"*, match you to one of 25 swaps (5 × 5).
2. **A personal link is your login.** Each user gets an anonymous code like `?u=blue-river-42` in their link. No names, emails or passwords.
3. **Daily check-in (about 10 seconds).** Did you swap today (Yes / Kinda / No), hours of sleep, mood, and whether it was a normal or off-schedule day. Screen time and substance use are optional and skippable.
4. **Forgiving progress.** The app shows "4 of the last 7 days" instead of a streak that resets to zero. "Kinda" counts, and a missed day gets a kind message ("Off days happen. Tomorrow's a fresh one.").

## The behavioral economics behind it

| Idea | How Swap uses it |
|---|---|
| **Present bias:** the immediate reward beats the long-term goal | Swaps are tiny and immediate, so the alternative competes with the temptation right away |
| **Implementation intentions:** "when X happens, I'll do Y" | Each swap is tied to a specific time-stealer, chosen in advance |
| **Commitment to your future self** | You pick the swap in a calm moment, not when the urge hits |
| **Temptation bundling** (Katy Milkman) | Some swaps pair something you enjoy with something you avoid, e.g. a playlist you only play while working |

The forgiving progress count comes straight from the interviews: students said pressure and "falling off" made them quit, so the app never makes a missed day feel like failure.

## Data and privacy

Users are identified only by a random code. The app stores three tables:

- **users:** code, sign-up time, time-stealer, want-more, current swap
- **checkins:** one row per user per day (swapped, sleep, mood, normal/off-schedule day, optional screen time and substance use)
- **events:** `onboarding_started`, `onboarding_finished`, `checked_in`, used to measure onboarding completion and day-1 and day-7 retention

The `data/` folder is in `.gitignore` and is never uploaded.

## Tech

- **Python + Streamlit** for the app (`app.py`)
- **Swap library** in `swaps.py`
- **Storage layer** in `db.py`: CSV files locally, moving to Google Sheets for deployment without changing the rest of the app

## Run it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the link Streamlit prints (usually http://localhost:8501).

## Roadmap

- [x] Onboarding and 25-option swap library
- [x] Personal-link login
- [x] Daily check-in with a forgiving 7-day count
- [ ] Move storage to Google Sheets and deploy on Streamlit Community Cloud
- [ ] "My patterns" screen after 7 check-ins: sleep and mood on swap days vs. non-swap days
- [ ] Analyze retention and check-in data in R
- [ ] v2: shareable monthly progress cards, email or text reminders

---

Built by **Alistair Benjo**, Economics & Information Science at the University of Maryland · [LinkedIn](https://www.linkedin.com/in/alistair-benjo-283a19350/)
