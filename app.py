import streamlit as st
import arxiv as arxiv_lib
from langchain_groq import ChatGroq
from langchain_community.utilities import WikipediaAPIWrapper, DuckDuckGoSearchAPIWrapper
from langchain_core.tools import tool
from langchain_core.messages import ToolMessage
from langchain.agents import create_agent
import os
from dotenv import load_dotenv



## Arxiv and wikipedia Tools
arxiv_client = arxiv_lib.Client()

@tool
def arxiv(query: str) -> str:
    """Search arXiv for scientific research papers. Use for questions about research, papers or academic topics."""
    try:
        search_query = arxiv_lib.Search(query=query, max_results=2)
        papers = list(arxiv_client.results(search_query))
        if not papers:
            return "No papers found on arXiv."
        return "\n\n".join(
            f"Title: {p.title}\nPublished: {p.published.date()}\nSummary: {p.summary[:500]}"
            for p in papers
        )
    except Exception as e:
        return f"arXiv search failed ({e}). Try the search or wikipedia tool instead."



wiki_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=1000)

@tool
def wikipedia(query: str) -> str:
    """Look up general knowledge and definitions on Wikipedia."""
    try:
        return wiki_wrapper.run(query)
    except Exception as e:
        return f"Wikipedia lookup failed ({e}). Try the search or arxiv tool instead."



ddg = DuckDuckGoSearchAPIWrapper(region="de-de", max_results=5)

@tool
def search(query: str) -> str:
    """Search the web with DuckDuckGo for current information."""
    try:
        return ddg.run(query)
    except Exception as e:
        return f"Web search failed ({e}). Try the arxiv or wikipedia tool instead."


st.title("🔎 LangChain - Chat with search")
st.write(
    "Ask anything — the agent searches the web (DuckDuckGo), arXiv and Wikipedia "
    "to find the answer, using an open-source LLM on Groq."
)

## Sidebar for settings
st.sidebar.title("Settings")
api_key=st.sidebar.text_input("Enter your Groq API Key:",type="password")

if "messages" not in st.session_state:
    st.session_state["messages"]=[
        {"role":"assistant","content":"Hi,I'm a chatbot who can search the web. How can I help you?"}
    ]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg['content'])

if prompt := st.chat_input(placeholder="What is machine learning?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    llm = ChatGroq(groq_api_key=api_key, model_name="openai/gpt-oss-20b")
    tools = [search, arxiv, wikipedia]

    search_agent = create_agent(
        llm,
        tools,
        system_prompt="You are a helpful assistant. Use the search, arXiv and Wikipedia tools when you need up-to-date or factual information.",
    )

    with st.chat_message("assistant"):
        with st.spinner("Searching..."):
            result = search_agent.invoke({"messages": st.session_state.messages})
        response = result["messages"][-1].content
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.write(response)

        # NEW: show which tools the agent used
        tool_steps = [m for m in result["messages"] if isinstance(m, ToolMessage)]
        if tool_steps:
            with st.expander(f"🔧 Tools used ({len(tool_steps)})"):
                for m in tool_steps:
                    st.markdown(f"**{m.name}**")
                    st.caption(m.content[:300])

