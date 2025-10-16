import streamlit as st
import firebase_admin
import firebase
from firebase_admin import db
import pandas as pd
from firebase_admin import firestore,credentials

st.set_page_config(page_title="Checked Accounts Database", page_icon="ℹ")

st.title("Checked Accounts List")
html_temp = """
<div style="background-color:#025246 ;padding:10px">
<h2 style="color:white;text-align:center;">The following accounts have been checked using our Website: </h2>
</div>
"""
st.markdown(html_temp, unsafe_allow_html=True)
# cred = credentials.Certificate("fir-9b596-firebase-adminsdk-qzbxq-628b962a4f.json")  # Provide the path to your service account key
# firebase_admin.initialize_app(cred, {
#                                   'databaseURL': "https://fir-9b596-default-rtdb.asia-southeast1.firebasedatabase.app/"
#                               })

# Initialize Firestore DB
db2 = firestore.client()
ref = db.reference("/username")
stored_rec = ref.get()
collection_ref = db2.collection('checked_accounts')
st.write("")
st.write("")

# Function to fetch data from Firestore
def fetch_data():
    docs = db2.collection('checked_accounts').stream()
    data = []
    for doc in docs:
        doc_data = doc.to_dict()
        doc_data['id'] = doc.id  # Add document ID for reference
        data.append(doc_data)
    return data

try:
    # df = pd.DataFrame.from_dict(stored_rec,orient="index", columns=["Fake/Real"])
    # st.dataframe(df, use_container_width=True)

# Add a document with auto-generated ID
    doc_ref = collection_ref.add({
    'username': db.reference("/username/name").get(),
    'status':  db.reference("/username/check").get(),
    'checked_at': firestore.SERVER_TIMESTAMP  # Use Firestore's server timestamp for 'checked at' field
    })

    # print("Data has been added to Firestore!")
    st.title("Checked Twitter Accounts")



# Fetch data from Firestore and store in DataFrame
    try:
        records = fetch_data()
        if records:
            df = pd.DataFrame(records)
            st.write(df)
        else:
            st.write("No records found in the database.")
    except Exception as e:
         st.error(f"An error occurred: {e}")
except ValueError:
    st.markdown("No accounts have been checked yet.")


