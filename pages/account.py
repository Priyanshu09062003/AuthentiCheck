import streamlit as st
import pyrebase
from streamlit_extras.switch_page_button import switch_page

# Set the page title and layout with a wider format
st.set_page_config(page_title="AuthentiCheck - Login", layout="centered")

# Firebase configuration
firebaseConfig = {
  "apiKey": "AIzaSyB6EKIIPtaN8MCsxoHqsbqtRH0hOGH01mI",
  "authDomain": "fir-9b596.firebaseapp.com",
  "databaseURL": "https://fir-9b596-default-rtdb.asia-southeast1.firebasedatabase.app",
  "projectId": "fir-9b596",
  "storageBucket": "fir-9b596.appspot.com",
  "messagingSenderId": "492906936105",
  "appId": "1:492906936105:web:256702f1f9ed8e42c32938",
  "measurementId": "G-9BLFE0S6QK"
}

# Initialize Firebase
firebase = pyrebase.initialize_app(firebaseConfig)
auth = firebase.auth()

# Streamlit UI for Login
st.title("Login to AuthentiCheck")

# Input fields for email and password
email = st.text_input("Enter your email")
password = st.text_input("Enter your password", type="password")

# Buttons for login and signup
login_button = st.button("Login")
signup_button = st.button("Sign Up")

# User authentication
if signup_button:
    try:
        user = auth.create_user_with_email_and_password(email, password)
        st.success("Account created successfully!")
    except:
        st.error("Failed to create account. Try again with a different email or check your password.")



if login_button:
    try:
        user = auth.sign_in_with_email_and_password(email, password)
        st.success("Login successful!")
        # Redirect to the main app after login
        # st.experimental_rerun()  # Refresh the app
        # switch_page('Checker')
        login_button_html = '''
        <form action="/Checker" method="get" target="_blank">
        <input type="submit" value="Check Fake Accounts" onclick="window.open('/account', '_blank', 'width=1200,height=800'); return false;">
        </form>
        '''
        st.markdown(login_button_html, unsafe_allow_html=True)
        
    except:
        st.error("Login failed. Check your email and password.")

# Display user info if logged in
if 'user' in st.session_state:
    st.write(f"Logged in as: {st.session_state['user']['email']}")
    logout_button = st.button("Logout")
    
    if logout_button:
        del st.session_state['user']
        st.success("You have been logged out.")
