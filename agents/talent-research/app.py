import json
import streamlit as st
from research import research
st.title("TalentResearch Agent")
st.caption("Source-assisted market research prototype")
question=st.text_input("Research question")
raw=st.text_area("Source excerpts as JSON", '[{"url":"https://example.com","excerpt":"Replace with verified public evidence."}]')
depth=st.slider("Planning depth",1,5,3)
if st.button("Research"):
    try:
        sources=json.loads(raw)
        if not isinstance(sources,list) or not all(isinstance(s,dict) and isinstance(s.get("url"),str) and isinstance(s.get("excerpt"),str) for s in sources):
            raise ValueError("Expected a list of URL and excerpt objects.")
        report=research(question,sources,depth)
        st.markdown(report)
        st.download_button("Export Markdown",report,"report.md")
    except Exception as e:
        st.error("Research failed. Check configuration and source format: "+type(e).__name__)
