
import streamlit as st
from deepagents import create_deep_agent
from langchain_ollama import ChatOllama

st.set_page_config(
    page_title="Deep Agents Research Assistant",
    page_icon="🤖"
)

st.title("🤖 Deep Agents Research Assistant")
st.caption("Deep Agents + Ollama + LangGraph")

@st.cache_resource
def create_agent():
    llm = ChatOllama(
        model="qwen2.5:1.5b-instruct",
        temperature=0,
        num_predict=400,
        timeout=180
    )

    return create_deep_agent(
        model=llm,
        system_prompt="""
You are a research assistant.
Create a concise report with:
1. Research plan
2. Introduction
3. Main concepts
4. Key findings
5. Applications
6. Advantages
7. Limitations
8. Conclusion

Do not invent statistics or sources.
You do not have live internet access.
"""
    )

topic = st.text_area(
    "Enter Research Topic",
    placeholder="Applications of Generative AI in Software Development"
)

if st.button("Generate Research Report"):
    if not topic.strip():
        st.warning("Enter a topic first.")
    else:
        try:
            agent = create_agent()

            with st.spinner("Generating report..."):
                result = agent.invoke(
                    {
                        "messages": [
                            {
                                "role": "user",
                                "content": f"Research this topic: {topic}"
                            }
                        ]
                    },
                    config={"recursion_limit": 8}
                )

            messages = result.get("messages", [])
            report = ""

            for msg in reversed(messages):
                if getattr(msg, "type", "") == "ai":
                    content = msg.content
                    if isinstance(content, str) and content.strip():
                        report = content
                        break

            if report:
                st.subheader("Research Report")
                st.markdown(report)

                st.download_button(
                    "Download Markdown Report",
                    data=report,
                    file_name="research_report.md",
                    mime="text/markdown"
                )
            else:
                st.error("Agent did not return a report.")

        except Exception as e:
            st.error(f"Error: {e}")
