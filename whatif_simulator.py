import streamlit as st

strings = {
    "English": {
        "title": "🔮 The 'What-If' Financial Simulator",
        "sub1": "📈 Test a Financial Life Event",
        "slider_text": "Simulate a Salary Change (%)",
        "calc_text": "Simulated Monthly Salary: **₹{ns:,.2f}** | 20% Fund: **₹{nv:,.2f}**",
        "sub2": "🤖 Choose Your Strategic Investment Advisor",
        "p1": "The Wealth Maximizer (Aggressive Growth Focus)",
        "p2": "The Conservative Protector (Capital Preservation Focus)",
        "btn": "Generate Strategy Allocation"
    },
    "हिंदी": {
        "title": "🔮 'क्या-अगर' वित्तीय सिम्युलेटर",
        "sub1": "📈 वित्तीय जीवन की घटना का परीक्षण करें",
        "slider_text": "वेतन परिवर्तन का अनुकरण करें (%)",
        "calc_text": "अनुकरणीय मासिक वेतन: **₹{ns:,.2f}** | 20% निवेश कोष: **₹{nv:,.2f}**",
        "sub2": "🤖 अपने रणनीतिक निवेश सलाहकार का चयन करें",
        "p1": "वेल्थ मैक्सिमाइज़र (आक्रामक विकास पर ध्यान)",
        "p2": "कंजर्वेटिव प्रोटेक्टर (पूंजी सुरक्षा पर ध्यान)",
        "btn": "रणनीति आवंटन उत्पन्न करें"
    },
    "తెలుగు": {
        "title": "🔮 ఒకవేళ ఇలా జరిగితే? ఫైనాన్షియల్ సిమ్యులేటర్",
        "sub1": "📈 మీ ఆర్థిక మార్పులను పరీక్షించండి",
        "slider_text": "జీతంలో మార్పును అనుకరించండి (%)",
        "calc_text": "అంచనా నెలవారీ జీతం: **₹{ns:,.2f}** | 20% పెట్టుబడి నిధి: **₹{nv:,.2f}**",
        "sub2": "🤖 మీ పెట్టుబడి వ్యూహ సలహాదారుని ఎంచుకోండి",
        "p1": "వెల్త్ మాక్సిమైజర్ (ఎక్కువ లాభాల వ్యూహం)",
        "p2": "కన్జర్వేటివ్ ప్రొటెక్టర్ (భద్రతా వ్యూహం)",
        "btn": "వ్యూహాత్మక కేటాయింపులను లెక్కించండి"
    }
}

lang = st.session_state.get("global_lang", "English")
t = strings[lang]

st.title(t["title"])
st.write("---")

salary = st.session_state.get('salary', 50000.0)

st.markdown(f"### {t['sub1']}")
salary_change = st.slider(t["slider_text"], -50, 100, 0, step=5)
new_salary = salary * (1 + salary_change / 100)
new_savings = new_salary * 0.20

st.write(t["calc_text"].format(ns=new_salary, nv=new_savings))

st.write("---")
st.markdown(f"### {t['sub2']}")
persona = st.selectbox("", [t["p1"], t["p2"]], label_visibility="collapsed")

if st.button(t["btn"]):
    st.success("Allocation Strategy Ready!")
    if "Maximizer" in persona or "मैक्सिमाइज़र" in persona or "మాక్సిమైజర్" in persona:
        st.markdown(f"""
        * 📊 **Equity Mutual Funds (70%):** ₹{new_savings*0.7:.2f}/mo
        * 🌍 **International Diversification (20%):** ₹{new_savings*0.2:.2f}/mo
        * 🪙 **Liquid Capital Buffer (10%):** ₹{new_savings*0.1:.2f}/mo
        """)
    else:
        st.markdown(f"""
        * 🏦 **PPF & Fixed Deposits (50%):** ₹{new_savings*0.5:.2f}/mo
        * 📈 **Sovereign Gold Bonds (20%):** ₹{new_savings*0.2:.2f}/mo
        * 💼 **Arbitrage Index Mutual Funds (30%):** ₹{new_savings*0.3:.2f}/mo
        """)
