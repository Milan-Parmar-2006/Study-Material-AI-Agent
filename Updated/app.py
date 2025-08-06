import streamlit as st
from utils.query_refiner import refine_query
from utils.fetch_videos import fetch_yt_videos
from utils.fetch_notes import fetch_notes
from utils.fetch_tutorials import fetch_tutorials
from utils.organize_content import organize_by_level
from utils.summary_quiz_generator import generate_summary_and_quiz

st.title("📚 Agentic AI - Your Learning Buddy")

query = st.text_input("Ask a question (Type your topic)...")

if st.button("Search"):
    with st.spinner("Refining your query..."):
        refined = refine_query(query)
        st.success(f"Refined Query: {refined}")

    with st.spinner("Fetching resources..."):
        videos = fetch_yt_videos(refined)
        notes = fetch_notes(refined)
        tutorials = fetch_tutorials(refined)

        all_resources = videos + notes + tutorials
        structured = organize_by_level(all_resources)

    st.subheader("📘 Learning Path")
    for level, resources in structured.items():
        st.markdown(f"### {level}")
        for r in resources:
            st.markdown(f"- [{r['title']}]({r['link']})")

    st.subheader("🧠 Summary & Quiz")
    result = generate_summary_and_quiz(refined)
    st.markdown(result)