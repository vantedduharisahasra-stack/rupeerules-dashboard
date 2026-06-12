import streamlit as st

strings = {
    "English": {
        "title": "🛡️ Emergency Fund Tracker & Survival Analyzer",
        "inp1": "Total accumulated emergency cash (₹):",
        "inp2": "Minimum monthly operational cost (₹):",
        "inp3": "Number of dependents:",
        "inp4": "Where do you live?",
        "sub1": "📊 Your Emergency Metrics",
        "metric1": "Current Survival Runway",
        "metric2": "Target Monthly Inflow (10%)",
        "btn": "Calculate Safety Score"
    },
    "हिंदी": {
        "title": "🛡️ आपातकालीन कोष ट्रैकर और उत्तरजीविता विश्लेषक",
        "inp1": "कुल संचित आपातकालीन नकद (₹):",
        "inp2": "न्यूनतम मासिक परिचालन लागत (₹):",
        "inp3": "आश्रितों की संख्या:",
        "inp4": "आप कहाँ रहते हैं?",
        "sub1": "📊 आपके आपातकालीन मेट्रिक्स",
        "metric1": "वर्तमान जीवन रक्षा रनवे",
        "metric2": "लक्षित मासिक प्रवाह (10%)",
        "btn": "सुरक्षा स्कोर की गणना करें"
    },
    "తెలుగు": {
        "title": "🛡️ అత్యవసర నిధి ట్రాకర్ & సర్వైవల్ అనలైజర్",
        "inp1": "మొత్తం జమ చేసిన అత్యవసర నగదు (₹):",
        "inp2": "కనీస నెలవారీ కార్యాచరణ ఖర్చు (₹):",
        "inp3": "ఆధారపడిన వారి సంఖ్య:",
        "inp4": "మీరు ఎక్కడ నివసిస్తున్నారు?",
        "sub1": "📊 మీ అత్యవసర కొలమానాలు",
        "metric1": "ప్రస్తుత సర్వైవల్ రన్‌వే",
        "metric2": "నెలవారీ లక్ష్య ఇన్ఫ్లో (10%)",
        "btn": "సేఫ్టీ స్కోర్‌ను లెక్కించండి"
    }
}

lang = st.session_state.get("global_lang", "English")
t = strings[lang]

st.title(t["title"])
st.write("---")

salary = st.session_state.get('salary', 50000.0)
target_contribution = salary * 0.10

col1, col2 = st.columns(2)
with col1:
    current_savings = st.number_input(t["inp1"], min_value=0.0, value=50000.0, step=5000.0)
    monthly_fixed_costs = st.number_input(t["inp2"], min_value=0.0, value=salary*0.60, step=2000.0)
with col2:
    family_size = st.number_input(t["inp3"], min_value=1, value=3)
    metro_city = st.selectbox(t["inp4"], ["Tier 1 Metro", "Tier 2 / Tier 3 City", "Rural Area"])

runway_months = current_savings / monthly_fixed_costs if monthly_fixed_costs > 0 else 0.0

st.write("---")
st.markdown(f"### {t['sub1']}")
m1, m2 = st.columns(2)
m1.metric(label=t["metric1"], value=f"{runway_months:.1f} Months")
m2.metric(label=t["metric2"], value=f"₹{target_contribution:,.2f}/mo")

st.write("---")
if st.button(t["btn"]):
    base_score = min(100, int(runway_months * 15))
    st.metric(label="Resilience Score", value=f"{base_score}/100")
