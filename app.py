import streamlit as st

st.set_page_config(page_title="RupeeRules Dashboard", layout="wide", initial_sidebar_state="expanded")

# 1. Initialize global states
if "global_lang" not in st.session_state:
    st.session_state["global_lang"] = None
if "user_api_key" not in st.session_state:
    st.session_state["user_api_key"] = ""

# 2. Show the language choice landing panel if nothing is selected yet
if st.session_state["global_lang"] is None:
    st.title("🌐 Welcome to RupeeRules / स्वागत है / సుస్వాగతం")
    st.write("---")
    st.markdown("### Please select your preferred language to proceed:")
    st.markdown("### कृपया आगे बढ़ने के लिए अपनी पसंदीदा भाषा चुनें:")
    st.markdown("### దయచేసి కొనసాగడానికి మీకు నచ్చిన భాషను ఎంచుకోండి:")
    
    chosen_lang = st.radio(
        label="Select Language:",
        options=["English", "हिंदी", "తెలుగు"],
        index=0,
        label_visibility="collapsed"
    )
    
    st.write("")
    if st.button("🚀 Proceed to Dashboard / आगे बढ़ें / కొనసాగించండి", use_container_width=True):
        st.session_state["global_lang"] = chosen_lang
        st.rerun()

# 3. Unlock main system pages once language is locked in
else:
    # --- Sidebar Configuration ---
    st.sidebar.markdown("### 🌐 App Language")
    st.session_state["global_lang"] = st.sidebar.selectbox(
        "Change Language / भाषा बदलें", 
        ["English", "हिंदी", "తెలుగు"], 
        index=["English", "हिंदी", "తెలుగు"].index(st.session_state["global_lang"])
    )
    
    st.sidebar.write("---")
    
    # --- BYOK (Bring Your Own Key/Token) Section ---
    st.sidebar.markdown("### 🔑 BYOK - AI Insights")
    
    # Text input labels based on chosen language
    key_labels = {
        "English": "Enter your Google AI Studio API Key:",
        "हिंदी": "अपनी Google AI Studio API कुंजी दर्ज करें:",
        "తెలుగు": "మీ Google AI Studio API కీని ఇక్కడ ఇవ్వండి:"
    }
    
    api_key_input = st.sidebar.text_input(
        key_labels[st.session_state["global_lang"]],
        value=st.session_state["user_api_key"],
        type="password",
        placeholder="AIzaSy..."
    )
    
    # Store key safely in global state to call later in model blocks
    if api_key_input:
        st.session_state["user_api_key"] = api_key_input
        
    st.sidebar.write("---")
    
    # Navigation system
    pages = {
        "📊 App Dashboard": [
            st.Page("home.py", title="Target Planner", icon="🏠"),
            st.Page("reality_check.py", title="Reality Check", icon="🔄"),
            st.Page("whatif_simulator.py", title="What-If Simulator", icon="🔮"),
            st.Page("emergency_planner.py", title="Emergency Tracker", icon="🛡️")
        ]
    }
    
    pg = st.navigation(pages)
    pg.run()
