

from dotenv import load_dotenv
import pandas as pd
import streamlit as st

from crewai import LLM


from crewai import Agent, Task, Crew
import yaml
from read_and_format_feedback import read_and_format_feedback



st.title("📤 Upload Feedback or Ticket Data")

# --- Create an upload form ---
with st.form("multi_upload_form"):
    uploaded_files = st.file_uploader(
        "Upload one or more CSV files (e.g., support_emails.csv, app_store_reviews.csv)",
        type=["csv"],
        accept_multiple_files=True
    )
    submit_button = st.form_submit_button("Process Files")

if submit_button:
    if not uploaded_files:
        st.warning("⚠️ Please upload at least one file.")
    else:
        st.success(f"✅ {len(uploaded_files)} file(s) uploaded successfully!")
        # --- Read and combine all CSVs ---
        dfs = []
        for file in uploaded_files:
            df = pd.read_csv(file)
            st.write(f"📄 Preview of **{file.name}**:")
            st.dataframe(df.head())
            dfs.append(df)

        formatted_feedback = read_and_format_feedback(dfs[1], dfs[0])
        total_count = len(formatted_feedback)
        st.write(f"Total feedback items to classify: {total_count}")

        # print(formatted_feedback)

        from prompts import Agent_Prompts, Task_Prompts
        from crew_Analyzer import Analyzer_Crew

        analyzer_crew = Analyzer_Crew(formatted_feedback)
        crew = analyzer_crew.crew

        result = crew.kickoff()
        # print(result)

        import json

        lst = json.loads(result.raw)
        # print(type(lst)) 

        # Convert to DataFrame
        df = pd.DataFrame(lst)

        # Store result in session_state so it persists across reruns
        st.session_state["classified_tickets"] = df

        st.subheader("🎟️ Tickets Table")
        st.dataframe(st.session_state["classified_tickets"], use_container_width=True)

       


# --- Approve and Save Button ---
if "classified_tickets" in st.session_state:
    df = st.session_state["classified_tickets"]

    if st.button("✅ Approve and Save to CSV"):
        df.to_csv("tickets.csv", index=False, encoding="utf-8")
        st.success("✅ Tickets approved and saved to `tickets.csv`!")