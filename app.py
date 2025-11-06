# Streamlit app entry point
import streamlit as st
import datetime

# Set page config
st.set_page_config(page_title="Health & Wellness Toolkit", layout="centered")

# Inject custom HTML and JS for cookie-based session
st.markdown("""
    <script>
        function setCookie(name, value, days) {
            var expires = "";
            if (days) {
                var date = new Date();
                date.setTime(date.getTime() + (days*24*60*60*1000));
                expires = "; expires=" + date.toUTCString();
            }
            document.cookie = name + "=" + (value || "")  + expires + "; path=/";
        }

        function getCookie(name) {
            var nameEQ = name + "=";
            var ca = document.cookie.split(';');
            for(var i=0;i < ca.length;i++) {
                var c = ca[i];
                while (c.charAt(0)==' ') c = c.substring(1,c.length);
                if (c.indexOf(nameEQ) == 0) return c.substring(nameEQ.length,c.length);
            }
            return null;
        }

        document.addEventListener("DOMContentLoaded", function() {
            let mood = getCookie("user_mood");
            if (mood) {
                document.getElementById("mood-display").innerText = "Your last mood: " + mood;
            }
        });
    </script>
""", unsafe_allow_html=True)

st.title("🌿 Health & Wellness Toolkit")
st.subheader("🌿 Designed and Devloped at GHS Chananke")
with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# Daily Tip
st.subheader("💡 Daily Wellness Tip")
st.info("Take a 5-minute walk outside to refresh your mind and body.")

# Breathing Exercise
st.subheader("🧘 Breathing Exercise")
st.markdown("""
    <div style="background-color:#f0f8ff;padding:10px;border-radius:10px;">
        <p>Try this: Inhale for 4 seconds, hold for 7 seconds, exhale for 8 seconds. Repeat 4 times.</p>
    </div>
""", unsafe_allow_html=True)

# Hydration Reminder
st.subheader("💧 Hydration Reminder")
water_intake = st.slider("How many glasses of water have you had today?", 0, 12, 0)
if water_intake < 8:
    st.warning("Try to drink at least 8 glasses of water today!")
else:
    st.success("Great job staying hydrated!")

# Mood Tracker
st.subheader("😊 Mood Tracker")
mood = st.selectbox("How are you feeling today?", ["Happy", "Stressed", "Tired", "Excited", "Neutral"])
if st.button("Save Mood"):
    st.markdown(f"<script>setCookie('user_mood', '{mood}', 1);</script>", unsafe_allow_html=True)
    st.success("Mood saved! Refresh to see it displayed.")

st.markdown('<p id="mood-display" style="font-weight:bold;"></p>', unsafe_allow_html=True)

# Footer
st.markdown("""
    <hr>
    <p style='text-align:center;'>Made with ❤️ for student wellness</p>
    <p style='text-align:center;'>Jagdev Singh Computer Faculty (8146553307) - Coder and Deployer for Health and Welness Toolkit</p>
""", unsafe_allow_html=True)
