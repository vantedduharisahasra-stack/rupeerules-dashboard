import streamlit as st
import plotly.graph_objects as go
from google import genai

# Local Translation Matrix
strings = {
    "English": {
        "title": "🔄 Expectation vs. Reality Check",
        "subtitle": "Adjust Your Actual Monthly Spend",
        "house": "Actual Household Spend (₹)",
        "save": "Actual Savings (₹)",
        "emer": "Actual Emergency Spend (₹)",
        "enjoy": "Actual Enjoyment Spend (₹)",
        "chart_title": "📊 Target vs. Reality Overlap Simulator",
        "ideal": "Ideal Target",
        "actual": "Actual Spent",
        "engine": "🧠 Smart Financial Analysis Engine",
        "btn": "Run Budget Gap Analysis",
        "deficit": "⚠️ **Deficit Warning:** You are outspending your monthly income by **₹{value:,.2f}**!",
        "deficit_rec": "**Tactical Recommendations:**\n* 📉 **Stop Lifestyle Creep:** Freeze non-essential online spending immediately.\n* 🔍 **Audit Subscriptions:** Check auto-debits for streaming apps you aren't using.",
        "house_warn": "⚡ **Friction Point:** Your household expenses are ₹{value:,.2f} over your target limit.",
        "house_rec": "**Tactical Recommendations:**\n* 🏠 **Fix Utility Leaks:** Negotiate premium bills and bundle utility profiles.\n* 🥦 **Meal Prepping:** Shifting to local bulk grocery cycles avoids food delivery surcharges.",
        "save_gap": "💰 **Savings Gap Detected:** Your savings pool is below your designated target profile.",
        "save_rec": "**Tactical Recommendations:**\n* 👑 **Pay Yourself First:** Set an automatic savings mandate on the exact date your salary is received.",
        "success": "🌟 **Flawless Allocation:** Your actual spending lines are perfectly optimized to meet your targets!",
        "ai_header": "🤖 BYOK Personal AI Financial Coach",
        "ai_no_key": "🔑 *Please enter your Google AI Studio API Key in the left sidebar to unlock real-time personalized AI coaching.*",
        "ai_btn": "Ask AI Financial Advisor",
        "ai_loading": "🧠 Querying Gemini for custom strategy strings...",
        "ai_prompt": """You are an expert Indian personal finance advisor coaching a middle-class individual. Their monthly income is Rs. {salary}. Based on their set target framework, their actual expenses are: Household: Rs. {act_house} (Target was Rs. {t_house}), Savings: Rs. {act_save} (Target was Rs. {t_save}), Emergency: Rs. {act_emer} (Target was Rs. {t_emer}), Enjoyment: Rs. {act_enjoy} (Target was Rs. {t_enjoy}). Provide 3 highly tactical, actionable pieces of micro-advice tailored to this data layout. Answer completely in the English language using a supportive yet firm tone."""
    },
    "हिंदी": {
        "title": "🔄 अपेक्षा बनाम वास्तविकता की जांच",
        "subtitle": "अपना वास्तविक मासिक खर्च समायोजित करें",
        "house": "वास्तविक घरेलू खर्च (₹)",
        "save": "वास्तविक बचत (₹)",
        "emer": "वास्तविक आपातकालीन खर्च (₹)",
        "enjoy": "वास्तविक आनंद खर्च (₹)",
        "chart_title": "📊 लक्ष्य बनाम वास्तविकता सिम्युलेटर",
        "ideal": "आदर्श लक्ष्य",
        "actual": "वास्तविक खर्च",
        "engine": "🧠 स्मार्ट वित्तीय विश्लेषण इंजन",
        "btn": "बजट अंतर विश्लेषण चलाएं",
        "deficit": "⚠️ **घाटे की चेतावनी:** आप अपनी मासिक आय से **₹{value:,.2f}** अधिक खर्च कर रहे हैं!",
        "deficit_rec": "**रणनीतिक सिफारिशें:**\n* 📉 **जीवनशैली पर नियंत्रण:** गैर-जरूरी ऑनलाइन खर्चों को तुरंत रोकें।\n* 🔍 **सदस्यता की जांच:** उन ऐप्स के ऑटो-डेबिट को बंद करें जिनका आप उपयोग नहीं कर रहे हैं।",
        "house_warn": "⚡ **तनाव बिंदु:** आपके घरेलू खर्च आपके लक्ष्य सीमा से ₹{value:,.2f} अधिक हैं।",
        "house_rec": "**रणनीतिक सिफारिशें:**\n* 🏠 **बिल कम करें:** इंटरनेट और बिजली के बिलों को नियंत्रित करें।\n* 🥦 **घर का खाना:** बाहर से खाना ऑर्डर करने के बजाय घर पर खाना बनाने को प्राथमिकता दें।",
        "save_gap": "💰 **बचत में कमी:** आपकी बचत आपके निर्धारित लक्ष्य से कम है।",
        "save_rec": "**रणनीतिक सिफारिशें:**\n* 🏦 **स्वचालित बचत:** वेतन आते ही म्यूचुअल फंड SIP चालू करें।",
        "success": "🌟 **उत्कृष्ट आवंटन:** आपका वास्तविक खर्च आपके लक्ष्यों को पूरा करने के लिए पूरी तरह से सही है!",
        "ai_header": "🤖 BYOK व्यक्तिगत एआई वित्तीय कोच",
        "ai_no_key": "🔑 *रीयल-टाइम वैयक्तिकृत एआई कोचिंग का उपयोग करने के लिए कृपया बाएं साइडबार में अपनी Google AI Studio API कुंजी दर्ज करें।*",
        "ai_btn": "एआई वित्तीय सलाहकार से पूछें",
        "ai_loading": "🧠 कस्टम रणनीति के लिए जेमिनी (Gemini) से जुड़ रहे हैं...",
        "ai_prompt": """You are an expert Indian personal finance advisor coaching a middle-class individual. Their monthly income is Rs. {salary}. Based on their set target framework, their actual expenses are: Household: Rs. {act_house} (Target was Rs. {t_house}), Savings: Rs. {act_save} (Target was Rs. {t_save}), Emergency: Rs. {act_emer} (Target was Rs. {t_emer}), Enjoyment: Rs. {act_enjoy} (Target was Rs. {t_enjoy}). Provide 3 highly tactical, actionable pieces of micro-advice tailored to this data layout. Answer completely and strictly in the Hindi language (हिंदी) using simple devanagari characters."""
    },
    "తెలుగు": {
        "title": "🔄 అంచనాలు వర్సెస్ వాస్తవికత పరిశీలన",
        "subtitle": "మీ అసలు నెలవారీ ఖర్చులను సర్దుబాటు చేయండి",
        "house": "అసలు ఇంటి ఖర్చులు (₹)",
        "save": "అసలు పొదుపు (₹)",
        "emer": "అసలు అత్యవసర ఖర్చులు (₹)",
        "enjoy": "అసలు వినోద ఖర్చులు (₹)",
        "chart_title": "📊 టార్గెట్ వర్సెస్ రియాలిటీ ఓవర్లాప్ సిమ్యులేటర్",
        "ideal": "ఆదర్శ లక్ష్యం",
        "actual": "అసలు ఖర్చు",
        "engine": "🧠 స్మార్ట్ ఫైనాన్షియల్ అనాలిసిస్ ఇంజిన్",
        "btn": "బడ్జెట్ గ్యాప్ విశ్లేషణను రన్ చేయండి",
        "deficit": "⚠️ **నష్ట హెచ్చరిక:** మీరు మీ నెలవారీ ఆదాయం కంటే **₹{value:,.2f}** ఎక్కువగా ఖర్చు చేస్తున్నారు!",
        "deficit_rec": "**చిట్కాలు:**\n* 📉 **ఖర్చులను తగ్గించండి:** ఆన్లైన్ షాపింగ్ను వెంటనే నిలిపివేయండి.\n* 🔍 **సబ్స్క్రిప్షన్ల తనిఖీ:** మీరు ఉపయోగించని యాప్ల ఆటో-డెబిట్లను రద్దు చేయండి.",
        "house_warn": "⚡ **సమస్య:** మీ ఇంటి ఖర్చులు మీ పరిమితి కంటే ₹{value:,.2f} ఎక్కువగా ఉన్నాయి.",
        "house_rec": "**చిట్కాలు:**\n* 🏠 **బిల్లుల నియంత్రణ:** ఇంటర్నెట్, కరెంట్ బిల్లులను తగ్గించుకోండి.\n* 🥦 **ఇంటి వంట:** బయట ఆర్డర్ చేయడం తగ్గించి, ఇంట్లోనే వండుకోవడానికి ప్రాధాన్యత ఇవ్వండి.",
        "save_gap": "💰 **తక్కువ పొదుపు:** మీ పొదుపు నిర్దేశిత లక్ష్యం కంటే తక్కువగా ఉంది.",
        "save_rec": "**చిట్కాలు:**\n* 🏦 **ఆటోమేటిక్ సేవింగ్స్:** శాలరీ పడగానే మ్యూచువల్ ఫండ్ SIPలు ఆటో-డెబిట్ అయ్యేలా చూసుకోండి.",
        "success": "🌟 **అద్భుతమైన నిర్వహణ:** మీ ఖర్చులు మీ లక్ష్యాలకు ఖచ్చితంగా సరిపోలుతున్నాయి!",
        "ai_header": "🤖 BYOK పర్సనల్ AI ఫైనాన్షియల్ కోచ్",
        "ai_no_key": "🔑 *నిజ సమయ వ్యక్తిగతీకరించిన AI కోచింగ్ను అన్లాక్ చేయడానికి దయచేసి ఎడమ సైడ్బార్లో మీ Google AI Studio API కీని నమోదు చేయండి.*",
        "ai_btn": "AI ఫైనాన్షియల్ అడ్వైజర్ని అడగండి",
        "ai_loading": "🧠 కస్టమ్ వ్యూహం కోసం జెమినీ (Gemini) ని సంప్రదిస్తోంది...",
        "ai_prompt": """You are an expert Indian personal finance advisor coaching a middle-class individual. Their monthly income is Rs. {salary}. Based on their set target framework, their actual expenses are: Household: Rs. {act_house} (Target was Rs. {t_house}), Savings: Rs. {act_save} (Target was Rs. {t_save}), Emergency: Rs. {act_emer} (Target was Rs. {t_emer}), Enjoyment: Rs. {act_enjoy} (Target was Rs. {t_enjoy}). Provide 3 highly tactical, actionable pieces of micro-advice tailored to this data layout. Answer completely and strictly in the Telugu language (తెలుగు)."""
    }
}

lang = st.session_state.get("global_lang", "English")
t = strings[lang]

st.title(t["title"])
st.write("---")

salary = st.session_state.get('salary', 50000.0)
t_house = st.session_state.get('t_house', salary * 0.6)
t_save = st.session_state.get('t_save', salary * 0.2)
t_emer = st.session_state.get('t_emer', salary * 0.1)
t_enjoy = st.session_state.get('t_enjoy', salary * 0.1)

st.markdown(f"### {t['subtitle']}")
col1, col2 = st.columns(2, gap="large")
with col1:
    act_house = st.slider(t["house"], 0.0, salary, t_house, step=500.0)
    act_save = st.slider(t["save"], 0.0, salary, t_save, step=500.0)
with col2:
    act_emer = st.slider(t["emer"], 0.0, salary, t_emer, step=500.0)
    act_enjoy = st.slider(t["enjoy"], 0.0, salary, t_enjoy, step=500.0)

st.write("---")
st.markdown(f"### {t['chart_title']}")

fig = go.Figure()
fig.add_trace(go.Bar(x=['Household', 'Savings', 'Emergency', 'Enjoyment'], y=[t_house, t_save, t_emer, t_enjoy], name=t["ideal"], marker_color='#064E3B'))
fig.add_trace(go.Bar(x=['Household', 'Savings', 'Emergency', 'Enjoyment'], y=[act_house, act_save, act_emer, act_enjoy], name=t["actual"], marker_color='#B45309'))
fig.update_layout(barmode='group', margin=dict(t=10, b=10, l=0, r=0), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
st.plotly_chart(fig, use_container_width=True)

st.write("---")
st.markdown(f"### {t['engine']}")

total_spent = act_house + act_save + act_emer + act_enjoy

if st.button(t["btn"], use_container_width=True):
    if total_spent > salary:
        st.error(t["deficit"].format(value=total_spent - salary))
        st.markdown(t["deficit_rec"])
    elif act_house > t_house:
        st.warning(t["house_warn"].format(value=act_house - t_house))
        st.markdown(t["house_rec"])
    elif act_save < t_save:
        st.info(t["save_gap"])
        st.markdown(t["save_rec"])
    else:
        st.success(t["success"])

st.write("---")
st.markdown(f"### {t['ai_header']}")

api_key = st.session_state.get("user_api_key", "").strip()

if not api_key:
    st.info(t["ai_no_key"])
else:
    if st.button(t["ai_btn"], type="primary", use_container_width=True):
        with st.spinner(t["ai_loading"]):
            try:
                client = genai.Client(api_key=api_key)
                
                constructed_prompt = t["ai_prompt"].format(
                    salary=salary,
                    act_house=act_house, t_house=t_house,
                    act_save=act_save, t_save=t_save,
                    act_emer=act_emer, t_emer=t_emer,
                    act_enjoy=act_enjoy, t_enjoy=t_enjoy
                )
                
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=constructed_prompt,
                )
                
                st.write("")
                st.markdown("### 📋 AI Strategic Audit:")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"❌ API Engine Error: {str(e)}")
