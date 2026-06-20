import streamlit as st
import json

st.set_page_config(page_title="Mainframe AI Agent")

st.title("🤖 Mainframe AI Incident Resolution Agent")

# Load knowledge base
with open("knowledge_base/incidents.json", "r") as f:
    incidents = json.load(f)

uploaded_file = st.file_uploader(
    "Upload a Job Log",
    type=["txt"]
)

if uploaded_file:
    content = uploaded_file.read().decode("utf-8")

    st.subheader("Uploaded Job Log")
    st.text_area("", content, height=300)

    found = False

    for incident in incidents:
        if incident["abend"] in content:
            st.success(f"Detected Abend: {incident['abend']}")
            st.write(f"**Root Cause:** {incident['cause']}")
            st.write(f"**Resolution:** {incident['resolution']}")
            found = True
            break

    if not found:
        st.warning("No known abend detected.")