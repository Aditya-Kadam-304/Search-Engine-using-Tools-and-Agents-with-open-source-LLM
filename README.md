<div align="center">
 
# 🔎 AI Search Agent — Web, arXiv & Wikipedia
 
**An AI agent that decides for itself where to look: the web, research papers, or Wikipedia — and shows you which sources it used.**
 
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://search-engine-using-tools-and-agents-with-open-source-llm.streamlit.app/)
 
**🚀 [Try the live demo](https://search-engine-using-tools-and-agents-with-open-source-llm.streamlit.app/)**
 
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-1.x-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/)
[![Groq](https://img.shields.io/badge/Groq-GPT--OSS--20B-F55036?style=for-the-badge&logoColor=white)](https://groq.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
 
[![DuckDuckGo](https://img.shields.io/badge/DuckDuckGo-Web%20Search-DE5833?style=for-the-badge&logo=duckduckgo&logoColor=white)](https://duckduckgo.com/)
[![arXiv](https://img.shields.io/badge/arXiv-Research%20Papers-B31B1B?style=for-the-badge&logo=arxiv&logoColor=white)](https://arxiv.org/)
[![Wikipedia](https://img.shields.io/badge/Wikipedia-Knowledge-000000?style=for-the-badge&logo=wikipedia&logoColor=white)](https://www.wikipedia.org/)
 
</div>
 
---
 
## 📖 Overview
 
This project is a **tool-calling AI agent** built with LangChain and Streamlit. You ask a question in a chat interface, and the agent decides on its own which tools to use to answer it:
 
- 🌐 **search** — live web results from DuckDuckGo
- 📚 **arxiv** — scientific research papers from arXiv
- 📖 **wikipedia** — general knowledge and definitions
 
Below each answer, a **"Tools used"** panel shows exactly which sources the agent consulted and what they returned, so answers are grounded in real sources rather than the model's memory alone.
---
 
## ✨ Features
 
- 🤖 **Autonomous tool selection** — the LLM chooses which tool(s) to call for each question
- 🔍 **Three knowledge sources** — web search, research papers and encyclopedia
- 🔧 **Transparent answers** — an expandable panel lists every tool call and its result
- 🛡️ **Fault-tolerant tools** — if a source fails, the tool reports the error to the agent, which switches to another source instead of crashing
- 💬 **Chat memory** — follow-up questions keep the context of the conversation
- ⚡ **Fast open-source LLM** — `openai/gpt-oss-20b` served by Groq
- 🔑 **Bring your own key** — the Groq API key is entered in the sidebar as a password field
 
---
 
## 🏗️ How It Works
 
```mermaid
flowchart LR
    U[❓ User Question] --> A[🤖 Agent<br/>gpt-oss-20b on Groq]
    A -->|decides| T{Which tool?}
    T --> S[🌐 search<br/>DuckDuckGo]
    T --> X[📚 arxiv<br/>Research papers]
    T --> W[📖 wikipedia<br/>Encyclopedia]
    S --> A
    X --> A
    W --> A
    A --> R[✅ Answer + 🔧 Tools used panel]
```
 
1. The user's question and the chat history are sent to the agent.
2. The LLM decides whether it needs a tool, and which one, using each tool's description.
3. The chosen tool runs and returns its result to the agent.
4. The agent may call more tools, then writes the final answer.
5. The app displays the answer and the list of tools used.
 
---
 
## 🛠️ Tech Stack
 
| Layer | Technology |
|---|---|
| **Agent framework** | [LangChain](https://www.langchain.com/) `create_agent` (LangGraph-based) |
| **LLM** | [Groq](https://groq.com/) — `openai/gpt-oss-20b` |
| **Web search** | [DuckDuckGo](https://duckduckgo.com/) via `ddgs` |
| **Research papers** | [arXiv API](https://arxiv.org/) via the `arxiv` Python client |
| **Encyclopedia** | [Wikipedia](https://www.wikipedia.org/) via LangChain's `WikipediaAPIWrapper` |
| **Frontend** | [Streamlit](https://streamlit.io/) chat components |
| **Environment** | [uv](https://docs.astral.sh/uv/), Python 3.10+ |
 
---
 
## 🧩 Design Decisions
 
**Custom tools instead of built-in wrappers.** Each tool is a small Python function decorated with `@tool`. This avoids version issues in the pre-built LangChain wrappers and gives full control over what each tool returns.
 
**Errors are returned, not raised.** Every tool wraps its call in `try / except` and returns a short error message on failure. The agent reads that message and tries another source, so a network problem or rate limit never crashes the app.
 
**Exact tool names in the system prompt.** The prompt names the tools exactly (`search`, `arxiv`, `wikipedia`), which prevents the model from calling a tool by a slightly different name.
 
---
 
## 📁 Project Structure
 
```
ai-search-agent-groq/
├── app.py              # Streamlit app — tools, agent and chat UI
├── requirements.txt    # Python dependencies
├── pyproject.toml      # Project metadata (uv)
└── README.md
```
 
---
 
## 🚀 Getting Started
 
### Prerequisites
 
- Python **3.10+**
- A free **[Groq API key](https://console.groq.com/keys)**
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (recommended) or pip
 
### 1. Clone the repository
 
```bash
git clone https://github.com/Aditya-Kadam-304/ai-search-agent-groq.git
cd ai-search-agent-groq
```
 
### 2. Install dependencies
 
**With uv (recommended):**
 
```bash
uv sync
```
 
**Or with pip:**
 
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
 
pip install -r requirements.txt
```
 
### 3. Run the app
 
```bash
uv run streamlit run app.py
# or, with an activated venv:
streamlit run app.py
```
 
The app opens at **http://localhost:8501**. Enter your Groq API key in the sidebar and start asking questions.
 
---
 
## 💡 Example Questions
 
Try these in the **[live app](https://search-engine-using-tools-and-agents-with-open-source-llm.streamlit.app/)** or locally:
 
| Question | Tool the agent typically uses |
|---|---|
| *What are the latest developments in AI agents?* | 🌐 search |
| *Summarise the paper "Attention Is All You Need"* | 📚 arxiv |
| *What is reinforcement learning?* | 📖 wikipedia |
| *Who proposed the Transformer and what was it used for?* | 📚 arxiv + 📖 wikipedia |
 
---
 
## ⚙️ Configuration
 
| Setting | Default | Where |
|---|---|---|
| LLM model | `openai/gpt-oss-20b` | `ChatGroq(model_name=...)` |
| Search region | `de-de` | `DuckDuckGoSearchAPIWrapper(region=...)` — e.g. `us-en`, `in-en` |
| Web results per search | `5` | `max_results` in the DuckDuckGo wrapper |
| arXiv papers per search | `2` | `max_results` in `arxiv_lib.Search` |
| Wikipedia text length | `1000` characters | `doc_content_chars_max` |
 
---
 
## ⚠️ Limitations
 
- Chat history is stored in memory and is cleared when the page is refreshed.
- The "Tools used" panel is shown for the latest answer only.
- DuckDuckGo may rate-limit frequent searches; the agent then falls back to arXiv or Wikipedia.
- Groq's free tier has rate limits on tokens per minute.
- The live demo is hosted on Streamlit Community Cloud and may take a few seconds to wake up if it hasn't been used recently.
- The live demo requires your own **[Groq API key](https://console.groq.com/keys)** (free to create).
 
---
 
## 🗺️ Roadmap
 
- [ ] Show the agent's steps live while it works (streaming)
- [ ] Add source links to each answer
- [ ] Persist chat history between sessions
- [x] Deploy to Streamlit Community Cloud
 
---
 
## 👤 Author
 
**Aditya Kadam**
 
[![GitHub](https://img.shields.io/badge/GitHub-Aditya--Kadam--304-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Aditya-Kadam-304)
 
<div align="center">
 
⭐ If you found this project useful, consider giving it a star!
 
</div>
 