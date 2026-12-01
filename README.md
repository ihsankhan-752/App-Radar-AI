Here is a polished, recruiter- and founder-ready **`README.md`** tailored specifically to your exact file layout (`src/schema/schemas.py`, `src/tools/tools.py`, `src/agents/sub_agents.py`, `src/agents/supervisor_agent.py`, `app.py`), GitHub repository (`ihsankhan-752/App-Radar-AI`), and contact links.

### `README.md`

````markdown
<div align="center">

# 📡 AppRadar AI

### Multi-Agent Mobile Competitive Intelligence Engine

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![LangChain](https://img.shields.io/badge/LangChain-Supervisor_Pattern-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://langchain.com)
[![Gemini](https://img.shields.io/badge/Google_Gemini-3.5_Flash_Lite-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev)
[![Pydantic](https://img.shields.io/badge/Pydantic-V2_Structured_Outputs-E92063?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev)
[![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)

**Turn any app idea, niche, or competitor name into a founder-ready Competitive Intelligence Battlecard across Google Play, Apple App Store, and Reddit.**

[Portfolio](https://ihsankhan.web.app) • [Report Bug](https://github.com/ihsankhan-752/App-Radar-AI/issues) • [Contact](mailto:ihsankhan886644@gmail.com)

</div>

---

## 🎯 Overview

Launching a mobile app without cross-store visibility means missing dominant monetization patterns on iOS, technical regressions on Android, and unfiltered user complaints buried in Reddit threads.

**AppRadar AI** solves this with a **Supervisor–Subagent multi-agent architecture**. Instead of stuffing a single prompt with noisy search snippets, a Lead Strategist Supervisor delegates platform-isolated research to specialized subagents, enforces strict **Pydantic V2** schemas on their outputs, and synthesizes an executive Markdown battlecard.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    User([Founder / Product Manager]) -->|App Idea or Niche| UI[Streamlit Glassmorphic UI]
    UI --> Supervisor[Lead Product Strategist Supervisor]

    Supervisor -->|Parallel Tool Dispatch| PlayTool[analyze_play_store_competitors]
    Supervisor -->|Parallel Tool Dispatch| AppTool[analyze_appstore_competitors]

    subgraph Android_Pipeline [Google Play Specialist Subagent]
        PlayTool --> PlayAgent[Play Store Subagent]
        PlayAgent --> T1[search_play_store]
        PlayAgent --> T2[search_reddit_reviews]
        PlayAgent -->|Validated JSON| Schema1[(StoreIntelReport)]
    end

    subgraph iOS_Pipeline [Apple App Store Specialist Subagent]
        AppTool --> AppAgent[App Store Subagent]
        AppAgent --> T3[search_appstore]
        AppAgent --> T2
        AppAgent -->|Validated JSON| Schema2[(StoreIntelReport)]
    end

    Schema1 --> Supervisor
    Schema2 --> Supervisor
    Supervisor -->|Executive Markdown Synthesis| Battlecard[Competitive Intelligence Battlecard]
```
````

### Why Supervisor + Subagent-as-a-Tool?

- **Context Isolation:** Raw Tavily search payloads stay inside each subagent's execution window. The Supervisor only ingests clean, schema-validated `StoreIntelReport` JSON objects.
- **Zero Store Cross-Contamination:** Domain-locked Tavily filters (`play.google.com`, `apps.apple.com`, `reddit.com`) prevent Android and iOS metrics from bleeding together.
- **Guaranteed Structured Contracts:** Both subagents enforce `response_format=StoreIntelReport` via Pydantic V2 before returning data upstream.

---

## ✨ Key Capabilities

- **Dual-Store Market Mapping:** Identifies top competing apps on both Google Play and the Apple App Store with store links, ratings, and monetization models.
- **Unfiltered Sentiment Mining:** Cross-references official store listings with real Reddit discussions (`reddit.com`) to uncover paywall friction, recurring bugs, and missing features.
- **Executive Battlecard Output:** Generates a structured Markdown report containing:

1. **Executive Snapshot** (saturation & monetization dynamics across iOS vs. Android)
2. **Cross-Platform Competitor Matrix** (side-by-side comparison table)
3. **Validated User Pain Points**
4. **Winning Wedge & MVP Strategy** (positioning, pricing, and 3 high-impact MVP features)

- **One-Click Export:** Download any generated battlecard directly as a `.md` file.

---

## 📂 Project Structure

```text
App-Radar-AI/
├── app.py                          # Streamlit frontend with custom CSS, animations & streaming reveal
├── requirements.txt                # Production Python dependencies
├── .gitignore                      # Excludes .env, virtual environments, and cache files
└── src/
    ├── schema/
    │   └── schemas.py              # Pydantic V2 models (CompetitorApp, StoreIntelReport)
    ├── tools/
    │   └── tools.py                # Domain-scoped Tavily search tools (Play Store, App Store, Reddit)
    └── agents/
        ├── sub_agents.py           # Play Store & App Store subagents + @tool JSON wrappers
        └── supervisor_agent.py     # Lead Strategist Supervisor orchestrating parallel research

```

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone [https://github.com/ihsankhan-752/App-Radar-AI.git](https://github.com/ihsankhan-752/App-Radar-AI.git)
cd App-Radar-AI

```

### 2. Create a Virtual Environment & Install Dependencies

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt

```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key

```

### 4. Launch the Application

```bash
python -m streamlit run app.py

```

---

## 🛠️ Tech Stack

| Layer                | Technology                              | Role                                                              |
| -------------------- | --------------------------------------- | ----------------------------------------------------------------- |
| **Orchestration**    | LangChain (`create_agent`)              | Supervisor & Subagent-as-a-Tool workflow                          |
| **LLM**              | Google Gemini (`gemini-3.5-flash-lite`) | Parallel tool calling, structured extraction & synthesis          |
| **Data Validation**  | Pydantic V2                             | Strict schema enforcement (`StoreIntelReport`)                    |
| **Web Intelligence** | Tavily Search API                       | Domain-filtered live search across Play Store, App Store & Reddit |
| **Frontend**         | Streamlit + Custom CSS                  | Glassmorphic dashboard, live agent status cards & Markdown export |

---

## 👨‍💻 Author

**Ihsan Ullah (Ihsan Khan)** — Full-Stack & Agentic AI Developer

- 🌐 Portfolio: [ihsankhan.web.app](https://www.google.com/url?sa=E&source=gmail&q=https://ihsankhan.web.app)
- 🐙 GitHub: [@ihsankhan-752](https://github.com/ihsankhan-752)
- 📧 Email: [ihsankhan886644@gmail.com](https://www.google.com/search?q=mailto%3Aihsankhan886644%40gmail.com)
