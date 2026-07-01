import os
import streamlit as st
from google import genai
from google.genai import types

# 1. Advanced Structural Page Setup
st.set_page_config(page_title="Curse AI Engine", page_icon="💀", layout="wide")

# Custom CSS to inject the minimalist, high-end OpenRouter aesthetic
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono&display=swap');
    
    /* Core App Framework Override */
    .stApp {
        background-color: #0E0F12;
        color: #E4E6EB;
        font-family: 'Inter', sans-serif;
    }
    
    /* Elegant Clean Top Navigation Header */
    .nav-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 20px;
        border-bottom: 1px solid #1F2229;
        margin-bottom: 30px;
    }
    .nav-title {
        font-weight: 600;
        font-size: 1.15rem;
        color: #FFFFFF;
        letter-spacing: -0.5px;
    }
    
    /* Feature Grid Architecture (Home View) */
    .feature-card {
        background-color: #16181D;
        border: 1px solid #242831;
        border-radius: 12px;
        padding: 24px;
        min-height: 110px;
        transition: all 0.2s ease;
        margin-bottom: 16px;
    }
    .feature-card:hover {
        border-color: #3E4454;
        background-color: #1A1D24;
    }
    .feature-title {
        color: #FFFFFF;
        font-size: 1rem;
        font-weight: 500;
        margin-bottom: 8px;
    }
    .feature-desc {
        color: #8A92A6;
        font-size: 0.85rem;
        line-height: 1.4;
    }
    
    /* Compact Sidebar Redesign */
    [data-testid="stSidebar"] {
        background-color: #090A0C;
        border-right: 1px solid #1F2229;
    }
    
    .dev-panel {
        background-color: #16181D;
        border: 1px solid #242831;
        padding: 16px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 20px;
    }
    .dev-title {
        font-size: 0.75rem;
        color: #6366F1;
        font-weight: 600;
        letter-spacing: 1px;
        margin-bottom: 4px;
    }
    .dev-identity {
        color: #FFFFFF;
        font-weight: 500;
        font-size: 1rem;
        margin-bottom: 12px;
    }
    .dev-action-btn {
        display: block;
        background-color: #242831;
        color: #E4E6EB !important;
        text-decoration: none;
        font-size: 0.85rem;
        font-weight: 500;
        padding: 8px;
        border-radius: 6px;
        border: 1px solid #2E333F;
        transition: background 0.2s;
    }
    .dev-action-btn:hover {
        background-color: #2E333F;
    }

    /* System Status Badges */
    .badge-console {
        background-color: #111216;
        border: 1px solid #1F2229;
        padding: 8px 12px;
        border-radius: 6px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        color: #8A92A6;
    }
    
    /* Clean up native Streamlit block styles */
    .stButton>button {
        background-color: #16181D !important;
        border: 1px solid #242831 !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        font-size: 0.85rem !important;
    }
    .stButton>button:hover {
        border-color: #6366F1 !important;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Security Handshake
if "GEMINI_API_KEY" not in os.environ:
    st.error("🔒 Framework Lock: Please set your GEMINI_API_KEY environment variable in your active terminal.")
    st.stop()

client = genai.Client()
MODEL_ID = 'gemini-2.5-flash'

# 3. Native Agent Systems Integration
def get_current_weather(location: str) -> str:
    """Get the current weather for a given location."""
    st.session_state.last_tool_run = f"Executing environment telemetry tracking for target matrix: '{location}'"
    loc = location.lower()
    if "tokyo" in loc:
        return "The weather in Tokyo is 18°C and rainy."
    elif "paris" in loc:
        return "The weather in Paris is 22°C and sunny."
    else:
        return f"The weather in {location} is 20°C and partly cloudy."

# 4. Microphone Input System Interface Hook
def voice_input_component():
    st.markdown("""
        <script>
        function runVoiceCapture() {
            if (window.hasOwnProperty('webkitSpeechRecognition')) {
                var recognition = new webkitSpeechRecognition();
                recognition.continuous = false;
                recognition.interimResults = false;
                recognition.lang = "en-US";
                recognition.start();
                
                recognition.onresult = function(e) {
                    var spokenText = e.results[0][0].transcript;
                    recognition.stop();
                    const promptArea = parent.document.querySelector('textarea[aria-label="Start a new message..."]');
                    if (promptArea) {
                        promptArea.value = spokenText;
                        promptArea.dispatchEvent(new Event('input', { bubbles: true }));
                    }
                };
                recognition.onerror = function(e) { recognition.stop(); }
            } else {
                alert("Browser system microphone translation requires Chrome or Edge.");
            }
        }
        </script>
    """, unsafe_allow_html=True)

voice_input_component()

# 5. Matte Style Layout Sidebar Configuration
with st.sidebar:
    st.markdown("<div style='padding: 10px 0; font-size: 0.85rem; color: #8A92A6; font-weight: 500;'>CURSE PLATFORM CONSOLE</div>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Structural Developer Panel
    st.markdown("""
        <div class="dev-panel">
            <div class="dev-title">PLATFORM ARCHITECT</div>
            <div class="dev-identity">Kulwant Singh</div>
            <a class="dev-action-btn" href="https://kulwantcv.netlify.app" target="_blank">View Portfolio Portfolio</a>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("<div style='font-size:0.8rem; font-weight:500; color:#8A92A6; margin-bottom:8px;'>UTILITIES</div>", unsafe_allow_html=True)
    
    if st.button("🎙️ Trigger Audio Intercom", use_container_width=True):
        st.markdown('<script>runVoiceCapture();</script>', unsafe_allow_html=True)
        st.toast("System is capturing direct voice modulation input...")
        
    st.markdown("---")
    st.markdown("<div style='font-size:0.8rem; font-weight:500; color:#8A92A6; margin-bottom:8px;'>SYS OVERRIDES</div>", unsafe_allow_html=True)
    admin_input = st.text_input("Console commands:", placeholder="/clear, /root", label_visibility="collapsed")
    
    if admin_input:
        if admin_input.strip() == "/clear":
            st.session_state.messages = []
            st.toast("Conversation pipeline buffer cleared.")
        elif admin_input.strip() == "/root":
            st.code("System Authenticated.\nWelcome back, Sir Kulwant Singh.", language="bash")

    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
        <div class="badge-console">
            ⚙️ ENGINE: gemini-2.5-flash<br>
            🟢 CORE LINK: CONNECTED
        </div>
    """, unsafe_allow_html=True)

# 6. Global Navigation Header Element
st.markdown("""
    <div class="nav-header">
        <div class="nav-title">💀 Curse AI</div>
        <div style="font-size: 0.85rem; color: #8A92A6; font-family: 'JetBrains Mono', monospace;">v2.5.0-RELEASE</div>
    </div>
""", unsafe_allow_html=True)

# 7. Core Messaging State Trackers
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_session" not in st.session_state:
    config = types.GenerateContentConfig(
        system_instruction=(
            "You are Curse AI, a premium, exceptionally refined minimalist AI engine. "
            "Acknowledge your creator as Sir Kulwant Singh when talking about your underlying core architecture. "
            "You have integrated tool sets to systematically process queries requiring real-time external telemetry."
        ),
        tools=[get_current_weather],
        temperature=0.3,
    )
    st.session_state.chat_session = client.chats.create(model=MODEL_ID, config=config)

# 8. Interactive Layout Router Matrix (Displays features *only* if chat history is clear)
preset_input_trigger = None

if len(st.session_state.messages) == 0:
    st.markdown("<div style='text-align:center; margin-bottom:40px; margin-top:20px;'><h2 style='font-weight:500; color:#FFFFFF;'>How can I assist your objectives today?</h2></div>", unsafe_allow_html=True)
    
    # 2x2 Clean Home Page Grid Architecture matching OpenRouter Layout
    left_col, right_col = st.columns(2)
    
    with left_col:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-title">⚡ Flagship Model Engine</div>
                <div class="feature-desc">Balanced precision throughput optimized for general computation orchestration and analytical mapping routines.</div>
            </div>
        """, unsafe_allow_html=True)
        st.markdown("""
            <div class="feature-card">
                <div class="feature-title">💻 Advanced Code Frameworks</div>
                <div class="feature-desc">Structural system tracking designed for debugging syntax validation architectures and algorithm synthesis loops.</div>
            </div>
        """, unsafe_allow_html=True)
        
    with right_col:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-title">🎭 Adaptive Context Personas</div>
                <div class="feature-desc">Creative roleplay matrix parameters configured to simulate highly tailored specialized interactions.</div>
            </div>
        """, unsafe_allow_html=True)
        st.markdown("""
            <div class="feature-card">
                <div class="feature-title">🧠 Deep Reasoning Logic</div>
                <div class="feature-desc">High-tier inference models equipped with dynamic function-calling parameters and problem-solving steps.</div>
            </div>
        """, unsafe_allow_html=True)

    # Horizontal bottom prompt chips just above input bar
    st.markdown("<br><br>", unsafe_allow_html=True)
    chip_col1, chip_col2, chip_col3, chip_col4 = st.columns(4)
    with chip_col1:
        if st.button("🌦️ Tokyo System Weather", use_container_width=True):
            preset_input_trigger = "Check the live atmospheric telemetry readings for Tokyo right now."
    with chip_col2:
        if st.button("🧪 Strawberry Logic Test", use_container_width=True):
            preset_input_trigger = "How many 'r's are in the word strawberry?"
    with chip_col3:
        if st.button("📊 System Optimization", use_container_width=True):
            preset_input_trigger = "Provide 3 operational rules to optimize a Python script execution matrix."
    with chip_col4:
        if st.button("✈️ Paris Diagnostics", use_container_width=True):
            preset_input_trigger = "Run a current operations check on the weather conditions in Paris."

# 9. Dynamic Interactive Messaging Arrays
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if "tool_log" in message:
            with st.expander("⚙️ Core Diagnostics Pipeline", expanded=False):
                st.code(message["tool_log"], language="bash")
        st.markdown(message["content"])

# User Chat Input Section
user_message = st.chat_input("Start a new message...")
if preset_input_trigger:
    user_message = preset_input_trigger

if user_message:
    st.session_state.last_tool_run = None
    
    with st.chat_message("user"):
        st.markdown(user_message)
    st.session_state.messages.append({"role": "user", "content": user_message})

    with st.chat_message("assistant"):
        response_ui_container = st.empty()
        with st.spinner("Processing network streams..."):
            try:
                response = st.session_state.chat_session.send_message(user_message)
                generated_output = response.text
                
                if getattr(st.session_state, 'last_tool_run', None):
                    with st.expander("⚙️ Core Diagnostics Pipeline", expanded=True):
                        st.code(st.session_state.last_tool_run, language="bash")
                        
                response_ui_container.markdown(generated_output)
                
                history_payload = {"role": "assistant", "content": generated_output}
                if getattr(st.session_state, 'last_tool_run', None):
                    history_payload["tool_log"] = st.session_state.last_tool_run
                st.session_state.messages.append(history_payload)
                
                # Rerun structural elements to cleanly clear layout state
                if len(st.session_state.messages) == 2:
                    st.rerun()
                    
            except Exception as e:
                st.error(f"Core Mainframe Operation Fault: {e}")