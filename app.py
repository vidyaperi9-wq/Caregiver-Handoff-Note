import streamlit as st
import re

st.set_page_config(page_title="Caregiver Support Demo", page_icon="💙")

st.title("Caregiver Support Assistant (Demo Only)")

st.warning(
    "This tool is NOT a medical professional. It does not diagnose, treat, or change medications. "
    "If someone may be in danger, contact a healthcare professional or emergency services."
)

user_input = st.text_area("Describe what the person is experiencing:")

# --- keyword logic ---
CATEGORIES = {
    "urgent": ["not breathing", "unconscious", "choking", "seizure", "passed out"],
    "pain": ["pain", "hurts", "ache", "sore"],
    "fever": ["fever", "temperature", "hot", "chills"],
    "confusion": ["confused", "disoriented", "doesn't recognize", "memory loss"],
    "fall": ["fell", "fall", "slipped", "hit head"],
    "mood": ["sad", "crying", "anxious", "agitated", "angry"]
}

RESPONSES = {
    "urgent": "Possible emergency signs detected. Call emergency services or seek immediate medical help.",
    "pain": "Help them rest comfortably. Monitor severity and duration. Consider contacting a doctor if persistent.",
    "fever": "Offer fluids and rest. Monitor temperature regularly.Seek medical advice if fever persists.",
    "confusion": "Stay with the person. Keep environment calm and safe. Consider contacting a healthcare provider.",
    "fall": "Check for injuries. Avoid moving them if serious injury suspected. Seek medical evaluation if needed.",
    "mood": "Provide reassurance and calm presence. Encourage hydration and a comfortable environment."
}


def detect_categories(text):
    text = text.lower()
    found = []
    for category, keywords in CATEGORIES.items():
        for kw in keywords:
            if re.search(r"\\b" + re.escape(kw) + r"\\b", text):
                found.append(category)
                break
    return list(set(found))


if st.button("Analyze"):
    if not user_input.strip():
        st.info("Please enter a description first.")
    else:
        detected = detect_categories(user_input)

        if not detected:
            st.success("No specific concern pattern detected. Continue monitoring and provide comfort.")
        else:
            st.subheader("Suggested Care Actions")
            for d in detected:
                st.markdown(f"**{d.title()} Concern:** {RESPONSES[d]}")

st.divider()
st.caption("Demo educational tool only — not medical advice.")
