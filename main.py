import streamlit as st
from streamlit_extras.switch_page_button import switch_page
from streamlit_lottie import st_lottie
import requests

# Set the page title and layout
st.set_page_config(page_title="AuthentiCheck", layout="centered")

# # Function to load Lottie animations from URL
# def load_lottie_url(url: str):
#     r = requests.get(url)
#     if r.status_code != 200:
#         return None
#     return r.json()

# Load Lottie animation for visual engagement
# lottie_animation_url = "https://assets10.lottiefiles.com/packages/lf20_u4yrau.json"
# lottie_animation = load_lottie_url(lottie_animation_url)

# Typing animation using custom HTML/CSS
st.markdown("""
    <style>
    .typing-demo {
        width: 25ch;
        animation: typing 3.5s steps(25), blink-caret 0.75s step-end infinite;
        white-space: nowrap;
        overflow: hidden;
        border-right: 3px solid;
        font-size: 2.5rem;
        font-family: 'Courier New', Courier, monospace;
    }

    @keyframes typing {
        from { width: 0 }
        to { width: 25ch }
    }

    @keyframes blink-caret {
        from, to { border-color: transparent }
        50% { border-color: black; }
    }
    </style>
    <div class="typing-demo">Welcome to AuthentiCheck</div>
    """, unsafe_allow_html=True)

# Additional subheader and description
st.subheader("Identify Fake Twitter Profiles with Ease")

st.markdown("""
AuthentiCheck uses advanced algorithms and Twitter data to help you identify fake profiles. 
Ensure the authenticity of Twitter accounts before you interact with them.
""")

# Display Lottie animation
# st_lottie(lottie_animation, height=300, key="authenticheck-animation")

# Login button to redirect to the login page
st.markdown("### Get Started")
want_to_login = st.button("Login to AuthentiCheck")
if want_to_login:
    switch_page("account")

# Additional valuable content (FAQs or Testimonials)
st.markdown("""
---
### Frequently Asked Questions (FAQs)

1. **How does AuthentiCheck detect fake profiles?**
   AuthentiCheck uses a combination of AI algorithms and Twitter data analysis to identify patterns that are common among fake profiles, such as unusual follower-to-following ratios, automated posting behavior, and profile details like default images.

2. **Is the data I check private?**
   Yes, we take privacy seriously. No data is shared or stored permanently without your consent.

3. **What is the accuracy of AuthentiCheck?**
   Our tool is designed to deliver high accuracy, but no automated tool is perfect. We recommend using it as part of a broader strategy for verifying accounts.

### Testimonials
- "AuthentiCheck saved me from interacting with numerous bot accounts on Twitter!" - **A Social Media Manager**
- "I can now verify accounts before I trust them. It's a game-changer!" - **An Influencer**
---
""")

col1, col2, col3 = st.columns(3)

# Data Collection and Preparation Section (Column 1)
with col1:
    st.markdown("""
    <div style="background-color:white;padding:20px;border-radius:10px;margin-bottom:10px;box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);">
        <h2>Data Collection and Preparation</h2>
        <p><b>1. Data Sourcing:</b> Gather a diverse dataset of social media profiles from various platforms, including both genuine and fake profiles.</p>
        <p><b>2. Feature Extraction:</b> Extract relevant features from the collected data, encompassing textual, visual, and behavioral attributes.</p>
        <p><b>3. Data Preprocessing:</b> Clean and preprocess the data to handle missing values, normalize text, and standardize image sizes.</p>
        <div class="gradient">#1</div>
    </div>
    """, unsafe_allow_html=True)

# Model Development Section (Column 2)
with col2:
    st.markdown("""
    <div style="background-color:white;padding:20px;border-radius:10px;margin-bottom:10px;box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);">
        <h2>Model Development</h2>
        <p><b>1. Machine Learning Models:</b> Employ supervised learning algorithms to build a baseline model for profile authenticity prediction.</p>
        <p><b>2. Deep Learning Models:</b> Specialized deep neural networks for image and text analysis, leveraging CNNs and RNNs.</p>
        <p><b>3. Hyperparameter Tuning:</b> Optimize model hyperparameters for improved performance.</p>
        <div class="gradient">#2</div>
    </div>
    """, unsafe_allow_html=True)

# Model Training and Clustering Section (Column 3)
with col3:
    st.markdown("""
    <div style="background-color:white;padding:20px;border-radius:10px;margin-bottom:10px;box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);">
        <h2>Model Training and Clustering</h2>
        <p><b>1. Fake Profile Clustering:</b> Create a separate pipeline to collect and cluster fake social media profiles based on their common characteristics.</p>
        <p><b>2. Predictive Models for Impersonation:</b> Identify impersonation attempts using clustered fake profiles as training data.</p>
        <p><b>3. Advanced Monitoring:</b> Implement continuous monitoring of these clustered fake profiles to identify potential threats.</p>
        <div class="gradient">#3</div>
    </div>
    """, unsafe_allow_html=True)
