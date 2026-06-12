import streamlit as st
import plotly.graph_objects as go

# Local Translation Matrix
strings = {
    "English": {
        "title": "🏠 RupeeRules: Personal Financial Target Planner",
        "welcome": "Welcome to **RupeeRules**! This tool helps you split your monthly income using tactical, inflation-adjusted budgeting rules built specifically for Indian economic conditions.",
        "input_header": "💰 Enter Your Financial Profile",
        "salary_label": "Your Net Monthly Income / Take-Home Salary (₹):",
        "strategy_label": "Select Allocation Framework Strategy Rule:",
        "rule_1": "60-20-10-10 Tactical Rule (Aggressive Action Framework)",
        "rule_2": "50-30-20 Classic Rule (Balanced Asset Distribution)",
        "rule_custom": "🛠️ Custom Strategy (Define Your Own Ratios)",
        "custom_header": "⚙️ Configure Your Custom Ratios (Must equal 100%)",
        "slider_house": "Household & Fixed Living Costs (%)",
        "slider_save": "Wealth Compounding & Savings (%)",
        "slider_emer": "Emergency Net & Protection Buffer (%)",
        "slider_enjoy": "Lifestyle, Dining & Enjoyment (%)",
        "error_total": "⚠️ Total allocation must equal exactly 100%. Current total: {total}%",
        "output_header": "📊 Automated Ideal Target Milestone Allocations",
        "house": "🏠 Household & Fixed Living Costs",
        "save": "💰 Wealth Compounding & Savings",
        "emer": "🛡️ Emergency Net & Protection Buffer",
        "enjoy": "🍿 Lifestyle, Dining & Enjoyment",
        "chart_title": "🎯 Projected Ideal Budget Distribution Pie Chart",
        "saved_msg": "✅ Baseline Financial Profiles locked into memory! Navigate to 'Reality Check' in the top menu to compare your actual spending lines."
    },
    "हिंदी": {
        "title": "🏠 रूपीरूल्स: व्यक्तिगत वित्तीय लक्ष्य योजनाकार",
        "welcome": "**रूपीरूल्स (RupeeRules)** में आपका स्वागत है! यह टूल भारतीय आर्थिक स्थितियों के लिए विशेष रूप से बनाए गए रणनीतिक बजट नियमों का उपयोग करके आपकी मासिक आय को विभाजित करने में मदद करता है।",
        "input_header": "💰 अपना वित्तीय प्रोफ़ाइल दर्ज करें",
        "salary_label": "आपकी शुद्ध मासिक आय / घर ले जाने वाला वेतन (₹):",
        "strategy_label": "आवंटन रणनीति नियम का चयन करें:",
        "rule_1": "60-20-10-10 सामरिक नियम (आक्रामक विकास ढांचा)",
        "rule_2": "50-30-20 क्लासिक नियम (संतुलित संपत्ति वितरण)",
        "rule_custom": "🛠️ कस्टम रणनीति (अपने खुद के अनुपात परिभाषित करें)",
        "custom_header": "⚙️ अपने कस्टम अनुपात कॉन्फ़िगर करें (कुल 100% होना चाहिए)",
        "slider_house": "घरेलू और निश्चित जीवनयापन लागत (%)",
        "slider_save": "धन संचय और बचत (%)",
        "slider_emer": "आपातकालीन सुरक्षा कोष (%)",
        "slider_enjoy": "जीवनशैली, खान-पान और मनोरंजन (%)",
        "error_total": "⚠️ कुल आवंटन बिल्कुल 100% होना चाहिए। वर्तमान कुल: {total}%",
        "output_header": "📊 स्वचालित आदर्श लक्ष्य मील का पत्थर आवंटन",
        "house": "🏠 घरेलू और निश्चित जीवनयापन लागत",
        "save": "💰 धन संचय और बचत",
        "emer": "🛡️ आपातकालीन सुरक्षा कोष",
        "enjoy": "🍿 जीवनशैली, खान-पान और मनोरंजन",
        "chart_title": "🎯 अनुमानित आदर्श बजट वितरण पाई चार्ट",
        "saved_msg": "✅ आधारभूत वित्तीय प्रोफ़ाइल सुरक्षित हो गई है! अपने वास्तविक खर्चों की तुलना करने के लिए शीर्ष मेनू में 'अपेक्षा बनाम वास्तविकता' (Reality Check) पर जाएं।"
    },
    "తెలుగు": {
        "title": "🏠 రూపీలూల్స్: పర్సనల్ ఫైనాన్షియల్ టార్గెట్ ప్లానర్",
        "welcome": "**రూపీరూల్స్ (RupeeRules)** కి సుస్వాగతం! భారతీయ ఆర్థిక పరిస్థితులకు అనుగుణంగా మీ నెలవారీ ఆదాయాన్ని సరైన బడ్జెట్ నియమాలతో విభజించుకోవడానికి ఈ సాధనం సహాయపడుతుంది.",
        "input_header": "💰 మీ ఆర్థిక వివరాలను నమోదు చేయండి",
        "salary_label": "మీ నికర నెలవారీ ఆదాయం / చేతికి వచ్చే శాలరీ (₹):",
        "strategy_label": "బడ్జెట్ కేటాయింపు నియమాన్ని ఎంచుకోండి:",
        "rule_1": "60-20-10-10 టాక్టికల్ రూल (ఎక్కువ లాభాల వ్యూహం)",
        "rule_2": "50-30-20 క్లాసిక్ రూల్ (సమతుల్య ఆస్తి పంపిణీ)",
        "rule_custom": "🛠️ కస్టమ్ వ్యూహం (మీ స్వంత నిష్పత్తులను సెట్ చేయండి)",
        "custom_header": "⚙️ మీ నిష్పత్తులను సర్దుబాటు చేయండి (మొత్తం 100% అవ్వాలి)",
        "slider_house": "ఇల్లు & ఖచ్చితమైన జీవన ఖర్చులు (%)",
        "slider_save": "సంపద సృష్టి & పొదుపు (%)",
        "slider_emer": "అత్యవసర రక్షణ నిధి (%)",
        "slider_enjoy": "లైఫ్‌స్టైల్ & వినోద ఖర్చులు (%)",
        "error_total": "⚠️ మొత్తం కేటాయింపు ఖచ్చితంగా 100% ఉండాలి. ప్రస్తుతం: {total}%",
        "output_header": "📊 మీ ఆదర్శ బడ్జెట్ కేటాయింపులు",
        "house": "🏠 ఇల్లు & ఖచ్చితమైన జీవన ఖర్చులు",
        "save": "💰 సంపద సృష్టి & పొదుపు",
        "emer": "🛡️ అత్యవసర రక్షణ నిధి",
        "enjoy": "🍿 లైఫ్‌స్టైల్ & వినోద ఖర్చులు",
        "chart_title": "🎯 బడ్జెట్ పంపిణీ పై చార్ట్",
        "saved_msg": "✅ మీ ఆర్థిక వివరాలు సేవ్ చేయబడ్డాయి! మీ అసలు ఖర్చులతో పోల్చుకోవడానికి పై మెనూలోని 'అంచనాలు వర్సెస్ వాస్తవికత' (Reality Check) పేజీకి వెళ్ళండి."
    }
}

lang = st.session_state.get("global_lang", "English")
t = strings[lang]

st.title(t["title"])
st.markdown(t["welcome"])
st.write("---")

st.markdown(f"### {t['input_header']}")
salary = st.number_input(t["salary_label"], min_value=0.0, value=50000.0, step=1000.0)

# Strategy Dropdown including the Custom choice
rule_strategy = st.selectbox(t["strategy_label"], [t["rule_1"], t["rule_2"], t["rule_custom"]])

# Default fallback values for standard rules
p_house, p_save, p_emer, p_enjoy = 0.60, 0.20, 0.10, 0.10

if rule_strategy == t["rule_1"]:
    p_house, p_save, p_emer, p_enjoy = 0.60, 0.20, 0.10, 0.10
elif rule_strategy == t["rule_2"]:
    p_house, p_save, p_emer, p_enjoy = 0.50, 0.30, 0.10, 0.10
elif rule_strategy == t["rule_custom"]:
    st.write("---")
    st.markdown(f"### {t['custom_header']}")
    
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        c_house = st.slider(t["slider_house"], 0, 100, 40, step=5)
        c_save = st.slider(t["slider_save"], 0, 100, 30, step=5)
    with col_c2:
        c_emer = st.slider(t["slider_emer"], 0, 100, 15, step=5)
        c_enjoy = st.slider(t["slider_enjoy"], 0, 100, 15, step=5)
        
    total_percentage = c_house + c_save + c_emer + c_enjoy
    
    if total_percentage != 100:
        st.error(t["error_total"].format(total=total_percentage))
        # Freeze target calculations safely if invalid
        p_house, p_save, p_emer, p_enjoy = 0.0, 0.0, 0.0, 0.0
    else:
        p_house, p_save, p_emer, p_enjoy = c_house/100, c_save/100, c_emer/100, c_enjoy/100

# Compute absolute monetary goals
t_house = salary * p_house
t_save = salary * p_save
t_emer = salary * p_emer
t_enjoy = salary * p_enjoy

# Save calculations into Session State to dynamically reflect across other features
st.session_state['salary'] = salary
st.session_state['t_house'] = t_house
st.session_state['t_save'] = t_save
st.session_state['t_emer'] = t_emer
st.session_state['t_enjoy'] = t_enjoy

# Only render results/charts if configuration matches 100% exactly
if (p_house + p_save + p_emer + p_enjoy) > 0:
    st.write("---")
    st.markdown(f"### {t['output_header']}")

    col1, col2 = st.columns(2)
    with col1:
        st.metric(label=t["house"], value=f"₹{t_house:,.2f} ({int(p_house*100)}%)")
        st.metric(label=t["save"], value=f"₹{t_save:,.2f} ({int(p_save*100)}%)")
    with col2:
        st.metric(label=t["emer"], value=f"₹{t_emer:,.2f} ({int(p_emer*100)}%)")
        st.metric(label=t["enjoy"], value=f"₹{t_enjoy:,.2f} ({int(p_enjoy*100)}%)")

    st.write("---")
    st.markdown(f"### {t['chart_title']}")

    labels = [t["house"], t["save"], t["emer"], t["enjoy"]]
    values = [t_house, t_save, t_emer, t_enjoy]

    fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.4, marker=dict(colors=['#064E3B', '#047857', '#10B981', '#34D399']))])
    fig.update_layout(margin=dict(t=10, b=10, l=0, r=0), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

    st.success(t["saved_msg"])
