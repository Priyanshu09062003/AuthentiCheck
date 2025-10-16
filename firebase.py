import firebase_admin
import streamlit as st
from firebase_admin import credentials
if not firebase_admin._apps:
    cred = credentials.Certificate("fir-9b596-firebase-adminsdk-qzbxq-628b962a4f.json")
    firebase_admin.initialize_app(cred,
                              {
                                  'databaseURL': "https://fir-9b596-default-rtdb.asia-southeast1.firebasedatabase.app/"
                              })