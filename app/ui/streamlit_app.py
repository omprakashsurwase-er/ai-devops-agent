import streamlit as st
from app.orchestrator.agent import ask_agent

st.set_page_config(page_title="AI DevOps Agent", layout="wide")

st.title("AI DevOps Agent")

user_input = st.text_input(
    "Ask something about Kubernetes / EKS"
)

if st.button("Ask Agent"):

    if user_input:

        with st.spinner("Thinking..."):

            result = ask_agent(user_input)

            st.subheader("AI Response")
            st.write(result.get("ai_response"))

            if "tool_result" in result:
                st.subheader("Tool Result")
                st.json(result["tool_result"])
