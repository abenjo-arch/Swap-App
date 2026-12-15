"""Swap: pick what you'll do instead, before the urge hits.

Run it with:  streamlit run app.py
"""

from datetime import date

import streamlit as st

import db
from swaps import STEALERS, WANTS, get_swap

st.set_page_config(page_title="Swap", page_icon="🔁")

SWAP_ANSWERS = ["Yes", "Kinda", "No"]
DAY_ANSWERS = ["Normal", "Off-schedule"]
SUBSTANCE_ANSWERS = ["No", "Yes", "Rather not say"]
MOOD_FACES = ["😞", "🙁", "😐", "🙂", "😀"]  # mood 1 to 5

# What we say after a check-in. Misses get kindness, never "you broke your streak".
LOGGED_MESSAGES = {
    "Yes": "Logged. Nice swap.",
    "Kinda": "Logged. Kinda counts.",
    "No": "Logged. Off days happen. Tomorrow's a fresh one.",
}


def show_onboarding():
    """Screen 1: two questions, then a suggested swap."""
    # Give this visitor a code as soon as they arrive, so we can count
    # how many people start onboarding vs. how many finish it.
    if "new_code" not in st.session_state:
        st.session_state.new_code = db.new_user_code()
        db.log_event(st.session_state.new_code, "onboarding_started")

    st.title("Swap 🔁")
    st.write("Pick what you'll do *instead*, before the urge hits.")

    stealer = st.radio("What steals your time most?", STEALERS, index=None)
    want = st.radio("What do you want more of?", WANTS, index=None)

    # Only show the swap once both questions are answered.
    if stealer and want:
        swap = get_swap(stealer, want)
        st.subheader("Your swap")
        st.info(swap)

        if st.button("I'll try it today", type="primary"):
            code = st.session_state.new_code
            db.create_user(code, stealer, want, swap)
            db.log_event(code, "onboarding_finished")

            # Put the code in the page address (?u=blue-river-42).
            # That address is the user's personal link and login.
            st.query_params["u"] = code
            st.session_state.just_joined = True
            st.rerun()


def show_home(user):
    """Screen 2 (for now): today's swap. The check-in comes in build step 3."""
    if st.session_state.get("just_joined"):
        st.session_state.just_joined = False
        st.success("You're in! 🎉")
        st.write(f"Your code is **{user['user_code']}**.")
        st.warning(
            "**Bookmark this page** or add it to your home screen. "
            "The link in your address bar is your login."
        )
        st.write("Tip: set a daily 9pm reminder on your phone to check in.")
        st.divider()

    st.title("Today's swap")
    st.info(user["current_swap"])
    st.caption(f"Because you said: {user['time_stealer']} → want more {user['want_more']}")

    st.divider()
    code = user["user_code"]
    today_checkin = db.get_checkin(code, date.today())
    if today_checkin and not st.session_state.get("editing_checkin"):
        show_checkin_done(code, today_checkin)
    else:
        show_checkin_form(code, today_checkin)


def show_checkin_form(code, existing):
    """Screen 2 check-in: about 10 seconds, once a day.

    If they already checked in today, the form starts with those answers
    and saving replaces them.
    """
    st.subheader("Daily check-in")
    existing = existing or {}

    def saved(field, cast=str):
        """Today's earlier answer for this field, or None."""
        value = existing.get(field)
        return cast(value) if value else None

    with st.form("checkin"):
        swapped = st.segmented_control(
            "Did you swap today?", SWAP_ANSWERS, key="swapped",
            default=saved("swapped"),
        )
        sleep = st.slider(
            "Hours of sleep last night", 3.0, 12.0,
            value=saved("sleep_hours", float) or 7.0, step=0.5, key="sleep",
        )
        st.markdown("How's your mood?")
        mood = st.feedback(
            "faces", key="mood",
            default=saved("mood", int) - 1 if saved("mood") else None,
        )
        normal_day = st.segmented_control(
            "Was today a normal day?", DAY_ANSWERS, key="normal_day",
            default=saved("normal_day"),
        )

        with st.expander("Optional"):
            screen_time = st.number_input(
                "Rough screen time today (hours)", 0.0, 24.0,
                value=saved("screen_time", float), step=0.5, key="screen_time",
            )
            substances = st.segmented_control(
                "Used anything today?", SUBSTANCE_ANSWERS, key="substances",
                default=saved("substances"),
                help="Private and skippable. Your check-ins are tied to your code, not your name.",
            )

        submitted = st.form_submit_button("Save check-in", type="primary", width="stretch")

    if submitted:
        missing = [
            name for name, value in [
                ("whether you swapped", swapped),
                ("your mood", mood),
                ("whether it was a normal day", normal_day),
            ] if value is None
        ]
        if missing:
            st.error("Please answer " + " and ".join(missing) + ".")
            return
        db.save_checkin(
            code, date.today(), swapped, sleep, mood + 1, normal_day,
            screen_time=screen_time, substances=substances,
        )
        db.log_event(code, "checked_in")
        st.session_state.editing_checkin = False
        st.session_state.just_checked_in = True
        st.rerun()


def show_checkin_done(code, checkin):
    """What the Today screen shows once today's check-in is saved."""
    if st.session_state.pop("just_checked_in", False):
        st.success(LOGGED_MESSAGES[checkin["swapped"]])

    days = db.swap_days_in_last_7(code)
    st.metric("Swapped in the last 7 days", f"{days} of 7")
    if days == 0:
        st.caption("Every day is a fresh start. Kinda counts too.")

    mood = MOOD_FACES[int(checkin["mood"]) - 1]
    st.caption(
        f"Today: swapped **{checkin['swapped']}** · {checkin['sleep_hours']}h sleep · "
        f"mood {mood} · {checkin['normal_day'].lower()} day"
    )
    if st.button("Edit today's check-in", icon=":material/edit:"):
        st.session_state.editing_checkin = True
        st.rerun()


# ---- Which screen to show ----
code = st.query_params.get("u")
user = db.get_user(code) if code else None

if user:
    show_home(user)
else:
    if code:
        st.warning("We couldn't find that link. Start fresh below.")
    show_onboarding()
