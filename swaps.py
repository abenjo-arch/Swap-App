"""The swap library: what to do *instead* of each time-stealer.

Edit these freely. This is where your own voice goes into the app.
"""

# The answer options for the two onboarding questions.
STEALERS = ["Scrolling", "Procrastinating", "Late nights", "Substances", "Spending"]
WANTS = ["Movement", "Music", "Calm", "Focus", "Creating"]

# One swap for every (time-stealer, wants-more) pair: 5 x 5 = 25.
SWAPS = {
    ("Scrolling", "Movement"): "Take a 10-minute walk and leave your phone at home.",
    ("Scrolling", "Music"): "Put on one full album side and just listen, phone opposite side of the room.",
    ("Scrolling", "Calm"): "Take 5 slow breaths with your eyes closed, then read 10 pages of a book.",
    ("Scrolling", "Focus"): "Set a 25-minute timer and do one task. Scroll after, guilt-free.",
    ("Scrolling", "Creating"): "Spend 15 minutes sketching, writing, or planning something of your own.",

    ("Procrastinating", "Movement"): "Do 20 jumping jacks, then start the task for just 5 minutes.",
    ("Procrastinating", "Music"): "Make a work playlist and only play it while you work.",
    ("Procrastinating", "Calm"): "Write down the one thing you're avoiding and its very first step, then act on it for 10 minutes.",
    ("Procrastinating", "Focus"): "Work 25 minutes on the hardest task first, then take a break.",
    ("Procrastinating", "Creating"): "Give 20 minutes to your own project before opening any apps.",

    ("Late nights", "Movement"): "Stretch for 5 minutes, then lights off.",
    ("Late nights", "Music"): "Play one calm song in bed with your phone across the room.",
    ("Late nights", "Calm"): "Do 5 minutes of slow breathing, then lights off by midnight.",
    ("Late nights", "Focus"): "Write tomorrow's top 3 tasks, then close the laptop for the night.",
    ("Late nights", "Creating"): "Journal for 10 minutes instead of scrolling in bed.",

    ("Substances", "Movement"): "When the urge hits, take a 15-minute walk or workout first.",
    ("Substances", "Music"): "Put on a song you love and wait it out. Decide after it ends.",
    ("Substances", "Calm"): "Take 10 slow breaths and drink a glass of water before deciding.",
    ("Substances", "Focus"): "Finish one small task first, then check in with yourself again.",
    ("Substances", "Creating"): "Sketch, journal, or work on your project for 20 minutes.",

    ("Spending", "Movement"): "Take a walk before buying anything. Still want it after? Then decide.",
    ("Spending", "Music"): "Close the cart and listen to one song. Decide after.",
    ("Spending", "Calm"): "Wait 24 hours before buying anything over $50.",
    ("Spending", "Focus"): "Work out how many hours of work it costs before you buy.",
    ("Spending", "Creating"): "Try making, fixing, or restyling something you already own first.",
}


def get_swap(stealer, want):
    """Return the swap for this pair of answers."""
    return SWAPS.get((stealer, want), "Take a 10-minute walk and leave your phone at home.")
