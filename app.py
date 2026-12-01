import os
import streamlit as st
from dotenv import load_dotenv
from src.agents.supervisor_agent import supervisor_agent

load_dotenv()

st.set_page_config(
    page_title="AppRadar AI — Mobile Competitive Intelligence",
    page_icon="📡",
    layout="wide",
)

# Hide Streamlit Community Cloud's default top-right toolbar and show animated developer badge
st.markdown(
    """
    <style>
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    #MainMenu,
    header [data-testid="baseButton-header"] {
        display: none !important;
        visibility: hidden !important;
    }

    @keyframes floatIcon {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-2.5px); }
    }

    .dev-topbar {
        position: fixed;
        top: 12px;
        right: 20px;
        z-index: 999999;
        display: flex;
        align-items: center;
        gap: 10px;
        background: rgba(24, 24, 27, 0.85);
        border: 1px solid rgba(255, 255, 255, 0.14);
        backdrop-filter: blur(10px);
        padding: 6px 14px;
        border-radius: 999px;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25);
    }

    .dev-link {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        color: #F4F4F5 !important;
        text-decoration: none !important;
        font-size: 0.82rem;
        font-weight: 500;
        padding: 3px 8px;
        border-radius: 999px;
        transition: background 0.2s ease, transform 0.2s ease;
    }

    .dev-link:hover {
        background: rgba(255, 255, 255, 0.10);
        transform: translateY(-1px);
    }

    .dev-icon {
        width: 15px;
        height: 15px;
        stroke: #60A5FA;
        animation: floatIcon 2.4s ease-in-out infinite;
        transition: transform 0.25s ease;
    }

    .dev-link:hover .dev-icon {
        transform: scale(1.15) rotate(-6deg);
    }

    .dev-divider {
        width: 1px;
        height: 14px;
        background: rgba(255, 255, 255, 0.18);
    }
    </style>

    <div class="dev-topbar">
        <a class="dev-link" href="mailto:ihsankhan886644@gmail.com" title="Email Ihsan Khan">
            <svg class="dev-icon" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="4" width="20" height="16" rx="3"></rect>
                <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path>
            </svg>
            <span>ihsankhan886644@gmail.com</span>
        </a>
        <span class="dev-divider"></span>
        <a class="dev-link" href="https://ihsankhan.web.app" target="_blank" rel="noopener noreferrer" title="Visit Portfolio">
            <svg class="dev-icon" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="10"></circle>
                <path d="M2 12h20"></path>
                <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path>
            </svg>
            <span>ihsankhan.web.app</span>
        </a>
    </div>
    """,
    unsafe_allow_html=True,
)


def extract_markdown_response(agent_result: dict) -> str:
    """Safely extract text from the final AIMessage across string and Gemini block formats."""
    last_message = agent_result["messages"][-1]

    if hasattr(last_message, "content_blocks") and last_message.content_blocks:
        text_parts = [
            block.text
            for block in last_message.content_blocks
            if getattr(block, "type", None) == "text"
        ]
        if text_parts:
            return "".join(text_parts)

    raw_content = last_message.content
    if isinstance(raw_content, list):
        return "".join(
            block.get("text", "") for block in raw_content if isinstance(block, dict)
        )
    return str(raw_content)


# --- Sidebar ---
with st.sidebar:
    st.title("📡 AppRadar AI")
    st.caption("Dual-Store Mobile Competitive Intelligence")
    st.divider()

    st.subheader("System Status")
    google_ok = bool(os.getenv("GOOGLE_API_KEY"))
    tavily_ok = bool(os.getenv("TAVILY_API_KEY"))

    st.markdown(f"**Gemini API:** {'✅ Connected' if google_ok else '❌ Missing `GOOGLE_API_KEY`'}")
    st.markdown(f"**Tavily Search:** {'✅ Connected' if tavily_ok else '❌ Missing `TAVILY_API_KEY`'}")
    st.divider()

    st.subheader("Example Prompts")
    st.markdown(
        "- *AI calorie & macro tracker with barcode scanning*\n"
        "- *Offline habit tracker with minimalist UI*\n"
        "- *Compare Notion vs. Obsidian mobile competitors*"
    )
    st.divider()

    if st.button("Clear Battlecard History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# --- Main Interface ---
st.header("AppRadar AI — Competitive Intelligence Battlecard")
st.write(
    "Enter an app idea, niche, or competitor name. The Supervisor dispatches specialized "
    "**Google Play**, **Apple App Store**, and **Reddit** subagents to synthesize a founder-ready battlecard."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Render prior conversation
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Handle new query
if prompt := st.chat_input("Describe your app idea or target niche..."):
    if not (google_ok and tavily_ok):
        st.error("Missing API keys in `.env`. Configure `GOOGLE_API_KEY` and `TAVILY_API_KEY` first.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.status("Dispatching Play Store & App Store agents...", expanded=True) as status:
            try:
                st.write("🔍 Researching Google Play Store & Reddit reviews...")
                st.write("🍎 Researching Apple App Store & Reddit reviews...")
                result = supervisor_agent.invoke(
                    {"messages": [{"role": "user", "content": prompt}]}
                )
                battlecard = extract_markdown_response(result)
                status.update(
                    label="Battlecard ready",
                    state="complete",
                    expanded=False,
                )
            except Exception as e:
                status.update(label="Research failed", state="error", expanded=True)
                st.error(f"Agent execution error: {e}")
                st.stop()

        st.markdown(battlecard)
        st.download_button(
            label="Download Battlecard (.md)",
            data=battlecard,
            file_name="appradar_battlecard.md",
            mime="text/markdown",
        )

    st.session_state.messages.append({"role": "assistant", "content": battlecard})