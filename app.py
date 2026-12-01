import os
import time
import streamlit as st
from dotenv import load_dotenv
from src.agents.supervisor_agent import supervisor_agent

load_dotenv()

st.set_page_config(
    page_title="AppRadar AI — Mobile Competitive Intelligence",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded",
)


def inject_modern_ui_css() -> None:
    """Inject modern glassmorphic styling, typography, and micro-animations."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

        /* Global App Canvas */
        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        [data-testid="stAppViewContainer"] {
            background: radial-gradient(circle at 15% 10%, rgba(99, 102, 241, 0.10), transparent 38%),
                        radial-gradient(circle at 85% 20%, rgba(168, 85, 247, 0.08), transparent 42%),
                        #0B0F19;
            color: #F8FAFC;
        }

        [data-testid="stHeader"] {
            background: transparent !important;
        }

        /* Hide Streamlit Community Cloud Default Top-Right Toolbar */
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stStatusWidget"],
        #MainMenu,
        header [data-testid="baseButton-header"] {
            display: none !important;
            visibility: hidden !important;
        }

        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0F1629 0%, #0B0F19 100%);
            border-right: 1px solid rgba(148, 163, 184, 0.12);
        }

        /* Animations */
        @keyframes radarPulse {
            0% {
                box-shadow: 0 0 0 0 rgba(99, 102, 241, 0.65);
            }
            70% {
                box-shadow: 0 0 0 12px rgba(99, 102, 241, 0);
            }
            100% {
                box-shadow: 0 0 0 0 rgba(99, 102, 241, 0);
            }
        }

        @keyframes iconFloat {
            0%, 100% {
                transform: translateY(0px);
            }
            50% {
                transform: translateY(-2.5px);
            }
        }

        @keyframes fadeSlideUp {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes shimmerSweep {
            0% {
                background-position: -200% 0;
            }
            100% {
                background-position: 200% 0;
            }
        }

        /* Top-Right Icon-Only Developer Dock */
        .dev-icon-dock {
            position: fixed;
            top: 14px;
            right: 22px;
            z-index: 999999;
            display: flex;
            align-items: center;
            gap: 8px;
            background: rgba(15, 23, 42, 0.78);
            border: 1px solid rgba(129, 140, 248, 0.28);
            backdrop-filter: blur(14px);
            padding: 6px 10px;
            border-radius: 999px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
            animation: fadeSlideUp 0.45s ease-out;
        }

        .dev-icon-btn {
            width: 34px;
            height: 34px;
            border-radius: 50%;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            background: rgba(30, 41, 59, 0.65);
            border: 1px solid rgba(129, 140, 248, 0.22);
            text-decoration: none !important;
            transition: all 0.25s ease;
        }

        .dev-icon-btn:hover {
            background: rgba(99, 102, 241, 0.28);
            border-color: rgba(165, 180, 252, 0.65);
            box-shadow: 0 0 14px rgba(99, 102, 241, 0.45);
            transform: translateY(-2px) scale(1.08);
        }

        .dev-svg {
            width: 17px;
            height: 17px;
            stroke: #A5B4FC;
            animation: iconFloat 2.6s ease-in-out infinite;
            transition: stroke 0.25s ease, transform 0.25s ease;
        }

        .dev-icon-btn:nth-child(2) .dev-svg {
            animation-delay: 0.4s;
        }

        .dev-icon-btn:hover .dev-svg {
            stroke: #FFFFFF;
            transform: rotate(-8deg);
        }

        .brand-badge {
            display: inline-flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 6px;
        }

        .radar-dot {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            background: #6366F1;
            animation: radarPulse 2.2s infinite;
        }

        .brand-title {
            font-size: 1.35rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            background: linear-gradient(135deg, #FFFFFF 0%, #A5B4FC 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        /* Hero Section */
        .hero-card {
            background: linear-gradient(145deg, rgba(30, 41, 59, 0.55), rgba(15, 23, 42, 0.75));
            border: 1px solid rgba(129, 140, 248, 0.22);
            border-radius: 16px;
            padding: 24px 28px;
            margin-top: 14px;
            margin-bottom: 22px;
            backdrop-filter: blur(14px);
            animation: fadeSlideUp 0.45s ease-out;
        }

        .hero-pill {
            display: inline-block;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #A5B4FC;
            background: rgba(99, 102, 241, 0.16);
            border: 1px solid rgba(99, 102, 241, 0.35);
            padding: 4px 10px;
            border-radius: 999px;
            margin-bottom: 10px;
        }

        .hero-title {
            font-size: 1.95rem;
            font-weight: 800;
            letter-spacing: -0.03em;
            margin: 0 0 8px 0;
            background: linear-gradient(90deg, #F8FAFC 0%, #C7D2FE 55%, #818CF8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .hero-sub {
            color: #94A3B8;
            font-size: 0.96rem;
            line-height: 1.55;
            margin: 0;
        }

        /* Animated Agent Pipeline Cards (Active State) */
        .agent-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            margin: 12px 0 8px 0;
        }

        .agent-node {
            background: linear-gradient(
                90deg,
                rgba(30, 41, 59, 0.65) 25%,
                rgba(99, 102, 241, 0.20) 50%,
                rgba(30, 41, 59, 0.65) 75%
            );
            background-size: 200% 100%;
            animation: shimmerSweep 2.4s infinite linear;
            border: 1px solid rgba(129, 140, 248, 0.28);
            border-radius: 12px;
            padding: 12px 14px;
        }

        .agent-node-title {
            font-size: 0.85rem;
            font-weight: 600;
            color: #E2E8F0;
            margin-bottom: 2px;
        }

        .agent-node-desc {
            font-size: 0.76rem;
            color: #94A3B8;
        }

        /* Chat Message Containers */
        [data-testid="stChatMessage"] {
            background: rgba(15, 23, 42, 0.62);
            border: 1px solid rgba(148, 163, 184, 0.12);
            border-radius: 14px;
            padding: 16px 20px;
            margin-bottom: 14px;
            animation: fadeSlideUp 0.35s ease-out;
        }

        /* Markdown Tables inside Battlecard */
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 14px 0;
            font-size: 0.88rem;
            border-radius: 10px;
            overflow: hidden;
        }

        th {
            background: rgba(99, 102, 241, 0.22) !important;
            color: #E0E7FF !important;
            font-weight: 600;
            text-align: left;
            padding: 10px 12px !important;
        }

        td {
            background: rgba(15, 23, 42, 0.55) !important;
            border-bottom: 1px solid rgba(148, 163, 184, 0.12) !important;
            padding: 9px 12px !important;
        }

        /* Sidebar Buttons */
        [data-testid="stSidebar"] .stButton > button {
            background: rgba(30, 41, 59, 0.55);
            color: #E2E8F0;
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 10px;
            text-align: left;
            font-size: 0.84rem;
            padding: 10px 12px;
            transition: all 0.2s ease;
        }

        [data-testid="stSidebar"] .stButton > button:hover {
            background: rgba(99, 102, 241, 0.22);
            border-color: rgba(129, 140, 248, 0.55);
            color: #FFFFFF;
            transform: translateX(3px);
        }

        /* Chat Input Box */
        [data-testid="stChatInput"] {
            border-radius: 14px;
        }
        </style>

        <div class="dev-icon-dock">
            <a class="dev-icon-btn" href="mailto:ihsankhan886644@gmail.com" title="Email" aria-label="Email">
                <svg class="dev-svg" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <rect x="2" y="4" width="20" height="16" rx="3"></rect>
                    <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path>
                </svg>
            </a>
            <a class="dev-icon-btn" href="https://ihsankhan.web.app" target="_blank" rel="noopener noreferrer" title="Portfolio" aria-label="Portfolio">
                <svg class="dev-svg" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <circle cx="12" cy="12" r="10"></circle>
                    <path d="M2 12h20"></path>
                    <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path>
                </svg>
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


def stream_battlecard(markdown_text: str):
    """Yield smooth chunks for a responsive typewriter reveal."""
    for line in markdown_text.splitlines(keepends=True):
        yield line
        time.sleep(0.015)


inject_modern_ui_css()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "queued_prompt" not in st.session_state:
    st.session_state.queued_prompt = None

# --- Clean, Action-Oriented Sidebar ---
with st.sidebar:
    st.markdown(
        """
        <div class="brand-badge">
            <span class="radar-dot"></span>
            <span class="brand-title">AppRadar AI</span>
        </div>
        <p style="color:#94A3B8; font-size:0.84rem; margin-top:0;">
            Dual-Store Mobile Market &amp; Sentiment Intelligence
        </p>
        """,
        unsafe_allow_html=True,
    )
    st.divider()

    st.markdown(
        "<p style='font-size:0.76rem; font-weight:600; letter-spacing:0.06em; "
        "text-transform:uppercase; color:#94A3B8; margin-bottom:8px;'>Quick Launch Niches</p>",
        unsafe_allow_html=True,
    )

    sample_prompts = [
        "AI calorie & macro tracker with barcode scan",
        "Minimalist offline habit tracker app",
        "AI personal fitness & workout coach",
        "Budget & expense tracker for freelancers",
    ]

    for idx, sample in enumerate(sample_prompts):
        if st.button(f"⚡ {sample}", key=f"sample_{idx}", use_container_width=True):
            st.session_state.queued_prompt = sample

    st.divider()

    if st.button("🗑️ Clear Battlecard History", key="clear_chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.queued_prompt = None
        st.rerun()


# --- Hero Banner ---
st.markdown(
    """
    <div class="hero-card">
        <span class="hero-pill">Multi-Agent Intelligence Engine</span>
        <h1 class="hero-title">Competitive Intelligence Battlecard</h1>
        <p class="hero-sub">
            Enter an app idea, niche, or competitor name. The Supervisor dispatches parallel
            <strong>Google Play</strong>, <strong>Apple App Store</strong>, and <strong>Reddit</strong>
            research subagents to uncover competitor gaps and build your winning MVP strategy.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Render Conversation History ---
for i, msg in enumerate(st.session_state.messages):
    avatar = "🧑‍💻" if msg["role"] == "user" else "📡"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])
        if msg["role"] == "assistant":
            st.download_button(
                label="⬇️ Export Battlecard (.md)",
                data=msg["content"],
                file_name=f"appradar_battlecard_{i}.md",
                mime="text/markdown",
                key=f"dl_{i}",
            )

# --- Handle Chat Input or Sidebar Quick-Launch Click ---
chat_prompt = st.chat_input("Describe your app idea, target niche, or competitor...")
active_prompt = chat_prompt or st.session_state.queued_prompt

if active_prompt:
    st.session_state.queued_prompt = None

    if not (os.getenv("GOOGLE_API_KEY") and os.getenv("TAVILY_API_KEY")):
        st.error("Missing `GOOGLE_API_KEY` or `TAVILY_API_KEY` in your `.env` file.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": active_prompt})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(active_prompt)

    with st.chat_message("assistant", avatar="📡"):
        with st.status("Supervisor dispatching multi-store research agents...", expanded=True) as status:
            st.markdown(
                """
                <div class="agent-grid">
                    <div class="agent-node">
                        <div class="agent-node-title">🤖 Play Store Agent</div>
                        <div class="agent-node-desc">Scanning Android rankings &amp; ratings</div>
                    </div>
                    <div class="agent-node">
                        <div class="agent-node-title">🍎 App Store Agent</div>
                        <div class="agent-node-desc">Analyzing iOS paywalls &amp; positioning</div>
                    </div>
                    <div class="agent-node">
                        <div class="agent-node-title">💬 Reddit Intel</div>
                        <div class="agent-node-desc">Mining unfiltered user pain points</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            try:
                result = supervisor_agent.invoke(
                    {"messages": [{"role": "user", "content": active_prompt}]}
                )
                battlecard = extract_markdown_response(result)
                status.update(
                    label="Battlecard synthesized across Google Play, App Store & Reddit",
                    state="complete",
                    expanded=False,
                )
            except Exception as e:
                status.update(label="Agent research interrupted", state="error", expanded=True)
                st.error(f"Execution error: {e}")
                st.stop()

        st.write_stream(stream_battlecard(battlecard))

        msg_idx = len(st.session_state.messages)
        st.download_button(
            label="⬇️ Export Battlecard (.md)",
            data=battlecard,
            file_name=f"appradar_battlecard_{msg_idx}.md",
            mime="text/markdown",
            key=f"dl_live_{msg_idx}",
        )

    st.session_state.messages.append({"role": "assistant", "content": battlecard})