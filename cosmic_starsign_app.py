import streamlit as st
import random
import csv
import datetime
from datetime import datetime as dt

# --- PAGE SETUP ---
st.set_page_config(page_title="Cosmic Star Sign Finder", page_icon="✨", layout="centered")

# --- COSMIC HEADER ---
st.markdown(
    """
    <h1 style='text-align:center; color:#ff4dff; font-size:50px;'>
        ✨ Cosmic Star Sign Finder ✨
    </h1>
    <p style='text-align:center; color:#66e0ff; font-size:20px;'>
        A neon‑soaked journey through the stars, just for you.
    </p>
    """,
    unsafe_allow_html=True
)

# --- FORCE UK DATE FORMAT VISUALLY ---
st.markdown("""
    <style>
        input[type="date"] {
            -webkit-date-format: "dd/mm/yyyy";
        }
    </style>
""", unsafe_allow_html=True)

# --- PERSONALITY DESCRIPTIONS ---
personalities = {
    "Aries": "Bold, fiery, unstoppable — a cosmic trailblazer.",
    "Taurus": "Grounded, loyal, and secretly the cosiest person alive.",
    "Gemini": "Quick-witted, curious, and a walking conversation starter.",
    "Cancer": "Soft-hearted, intuitive, and emotionally magical.",
    "Leo": "Radiant, dramatic, and born to shine like a supernova.",
    "Virgo": "Organised chaos with a heart of gold and a galaxy-sized brain.",
    "Libra": "Charming, balanced, and aesthetically gifted.",
    "Scorpio": "Mysterious, intense, and magnetic in every universe.",
    "Sagittarius": "Wild, adventurous, and allergic to boredom.",
    "Capricorn": "Ambitious, disciplined, and secretly hilarious.",
    "Aquarius": "Unique, visionary, and delightfully unpredictable.",
    "Pisces": "Dreamy, artistic, and spiritually tuned into other realms."
}

# --- DAILY HOROSCOPE ---
def daily_horoscope():
    messages = [
        "The universe is sending you good vibes today.",
        "A surprise may brighten your day — stay open to it.",
        "Your energy is magnetic right now.",
        "Today is a perfect day to trust your intuition.",
        "Someone is thinking of you fondly.",
        "A small risk could lead to a big reward.",
        "Your creativity is glowing — use it."
    ]
    return random.choice(messages)

# --- STAR SIGN CALCULATOR ---
def get_star_sign(day, month):
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries"
    if (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus"
    if (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini"
    if (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer"
    if (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo"
    if (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo"
    if (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra"
    if (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio"
    if (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius"
    if (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn"
    if (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius"
    if (month == 2 and day >= 19) or (month == 3 and day <= 20):
        return "Pisces"

# --- CSV SAVING ---
def save_to_csv(name, age, birthday, sign, places):
    filename = "cosmic_responses.csv"

    try:
        with open(filename, "r"):
            file_exists = True
    except FileNotFoundError:
        file_exists = False

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Name", "Age", "Birthday (UK)", "Star Sign", "Places Lived", "Timestamp"])

        writer.writerow([name, age, birthday, sign, "; ".join(places), dt.now().isoformat()])


# --- USER INPUT FORM ---
st.markdown("## 🌟 Tell me about yourself")

with st.form("cosmic_form"):
    name = st.text_input("What is your name?")
    age = st.text_input("How old are you?")

    # FIXED DATE INPUT (UK FORMAT + NO LIMITS)
    birthday = st.date_input(
        "When is your birthday?",
        min_value=datetime.date(1900, 1, 1),
        max_value=datetime.date.today()
    )

    location = st.text_input("Where do you live?")
    lived_elsewhere = st.text_area("List any other places you've lived (one per line):")

    submitted = st.form_submit_button("✨ Reveal My Cosmic Identity ✨")

# --- PROCESSING ---
if submitted:
    day = birthday.day
    month = birthday.month

    sign = get_star_sign(day, month)
    personality = personalities[sign]
    horoscope = daily_horoscope()

    # Convert to UK format
    birthday_str = birthday.strftime("%d/%m/%Y")

    places = [location] + [p.strip() for p in lived_elsewhere.split("\n") if p.strip()]

    # Save data
    save_to_csv(name, age, birthday_str, sign, places)

    # --- RESULTS ---
    st.markdown(
        f"""
        <div style='background-color:#330033; padding:25px; border-radius:15px;'>
            <h2 style='color:#ff66ff; text-align:center;'>✨ {name}, you are a {sign}! ✨</h2>
            <p style='color:#66e0ff; font-size:18px; text-align:center;'>{personality}</p>
            <p style='color:#99ffcc; font-size:20px; text-align:center;'>🔮 {horoscope}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### 🌍 Your Cosmic Journey Through Places")
    for p in places:
        st.markdown(f"- 🌟 **{p}**")

    st.success("Your cosmic data has been saved to *cosmic_responses.csv*")
