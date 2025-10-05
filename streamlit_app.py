import streamlit as st
import requests 

API_URL = "http://127.0.0.1:8000" # FastAPI server

st.title ("Personal Notes App")

# add notes
note_input = st.text_input("Write a note: ")
if st.button ("Add Note"):
    if note_input.strip():
        res = requests.post(f"{API_URL}/notes", params={"note": note_input})
        if res.status_code == 200:
            st.success("Note added!")
        else:
            st.error("Error ading note")

# show notes
st.subheader("Your Notes")
res = requests.get(f"{API_URL}/notes")
if res.status_code == 200:
    notes = res.json()
    if notes:
        for i, text in notes.items():
            coll, col2 = st.columns([4, 1])
            coll.write(f"{i}: {text}")
            if col2.button("X", key=i):
                requests.delete(f"{API_URL}/notes/{i}")
                st.experiment_rerun()
    else:
        st.info ("No notes yet.")

