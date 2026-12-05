
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="SakhiLens",
    page_icon="🌱",
    layout="wide"
)

# Language selection
language = st.sidebar.selectbox(
    "Choose language / భాషను ఎంచుకోండి",
    ["English", "తెలుగు"]
)

if language == "English":
    title = "Understand electricity. Make informed decisions."
    intro = (
        "SakhiLens helps people understand electricity "
        "information through simple explanations."
    )
    choose_day = "Choose a sample situation"
    result_title = "Your sample result"
    load_label = "Illustrative load level"
    situation_label = "Selected situation"
    explanation_title = "Why does this matter?"
    explanation = (
        "Understanding electricity use can help people ask "
        "better questions and make informed decisions. "
        "This example does not prove that electricity use "
        "or costs will decrease."
    )
    chart_title = "Example electricity levels"
    disclaimer = (
        "These are illustrative examples, not real measurements "
        "or predictions from the research model."
    )
else:
    title = "విద్యుత్ వినియోగాన్ని సులభంగా అర్థం చేసుకోండి."
    intro = (
        "విద్యుత్ వినియోగ సమాచారాన్ని సులభమైన మాటల్లో "
        "అర్థం చేసుకోవడానికి సఖీలెన్స్ సహాయపడుతుంది."
    )
    choose_day = "ఒక ఉదాహరణ పరిస్థితిని ఎంచుకోండి"
    result_title = "మీ ఉదాహరణ ఫలితం"
    load_label = "ఉదాహరణ విద్యుత్ లోడ్ స్థాయి"
    situation_label = "ఎంచుకున్న పరిస్థితి"
    explanation_title = "ఇది ఎందుకు ముఖ్యం?"
    explanation = (
        "విద్యుత్ వినియోగాన్ని అర్థం చేసుకోవడం వల్ల "
        "మంచి ప్రశ్నలు అడిగి, సరైన నిర్ణయాలు తీసుకోవచ్చు. "
        "ఈ ఉదాహరణ వల్ల విద్యుత్ వినియోగం లేదా ఖర్చు "
        "తగ్గుతుందని నిర్ధారణ కాదు."
    )
    chart_title = "ఉదాహరణ విద్యుత్ స్థాయులు"
    disclaimer = (
        "ఇవి కేవలం ఉదాహరణలు మాత్రమే. ఇవి నిజమైన కొలతలు "
        "లేదా పరిశోధన నమూనా అంచనాలు కావు."
    )

st.title("🌱 SakhiLens")
st.subheader(title)
st.write(intro)

st.info(disclaimer)

st.markdown(f"## ⚡ {choose_day}")

sample_days = {
    "Quiet morning": {
        "load": "Low",
        "level": 1
    },
    "Busy morning": {
        "load": "Medium",
        "level": 2
    },
    "Afternoon production": {
        "load": "High",
        "level": 3
    },
    "Busy evening": {
        "load": "Medium",
        "level": 2
    }
}

telugu_days = {
    "Quiet morning": "ప్రశాంతమైన ఉదయం",
    "Busy morning": "రద్దీగా ఉండే ఉదయం",
    "Afternoon production": "మధ్యాహ్నపు ఉత్పత్తి",
    "Busy evening": "రద్దీగా ఉండే సాయంత్రం"
}

day_keys = list(sample_days.keys())

if language == "English":
    day = st.selectbox(choose_day, day_keys)
else:
    day = st.selectbox(
        choose_day,
        day_keys,
        format_func=lambda key: telugu_days[key]
    )

selected = sample_days[day]
display_day = day if language == "English" else telugu_days[day]

st.markdown(f"### {result_title}")

col1, col2 = st.columns(2)

with col1:
    st.metric(load_label, selected["load"])

with col2:
    st.metric(situation_label, display_day)

st.markdown(f"## 💡 {explanation_title}")
st.write(explanation)

chart_data = pd.DataFrame({
    "Situation": [
        day if language == "English" else telugu_days[day]
        for day in day_keys
    ],
    "Illustrative level": [
        sample_days[key]["level"] for key in day_keys
    ]
})

fig = px.bar(
    chart_data,
    x="Situation",
    y="Illustrative level",
    title=chart_title,
    labels={
        "Situation": "Situation",
        "Illustrative level": "Example level"
    }
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("## 🌼 SakhiLens")
st.write(
    "Simple language • Visual explanations • "
    "Transparent examples"
)

st.caption("SakhiLens | Early research prototype")

st.markdown("---")
st.markdown("## 🧠 Did you understand? / మీరు అర్థం చేసుకున్నారా?")

if language == "English":
    st.write("**Question 1:** What does the current example show?")
    answer1 = st.radio(
        "Choose one answer:",
        ["A real AI prediction", "An illustrative example"],
        key="quiz_q1"
    )

    st.write("**Question 2:** Does this example prove that electricity costs will decrease?")
    answer2 = st.radio(
        "Choose one answer:",
        ["Yes", "No"],
        key="quiz_q2"
    )

    check_button = st.button("Check my answers", key="quiz_check")
else:
    st.write("**ప్రశ్న 1:** ప్రస్తుతం చూపిస్తున్న ఉదాహరణ ఏమిటి?")
    answer1 = st.radio(
        "ఒక సమాధానాన్ని ఎంచుకోండి:",
        ["నిజమైన AI అంచనా", "కేవలం ఒక ఉదాహరణ"],
        key="quiz_q1"
    )

    st.write("**ప్రశ్న 2:** ఈ ఉదాహరణ వల్ల విద్యుత్ ఖర్చులు తగ్గుతాయని నిర్ధారించగలమా?")
    answer2 = st.radio(
        "ఒక సమాధానాన్ని ఎంచుకోండి:",
        ["అవును", "కాదు"],
        key="quiz_q2"
    )

    check_button = st.button("నా సమాధానాలను తనిఖీ చేయండి", key="quiz_check")

if check_button:
    if language == "English":
        score = int(answer1 == "An illustrative example") + int(answer2 == "No")
        st.success(f"You got {score} out of 2 correct!")
        if score == 2:
            st.write("Excellent! You understand the difference between an example and a real prediction.")
        else:
            st.info("Remember: these are sample values, not real AI predictions.")
    else:
        score = int(answer1 == "కేవలం ఒక ఉదాహరణ") + int(answer2 == "కాదు")
        st.success(f"మీరు 2 ప్రశ్నల్లో {score} సరైన సమాధానాలు ఇచ్చారు!")
        if score == 2:
            st.write("చాలా బాగుంది! ఉదాహరణకు, నిజమైన AI అంచనాకు మధ్య తేడాను మీరు అర్థం చేసుకున్నారు.")
        else:
            st.info("గుర్తుంచుకోండి: ఇవి ఉదాహరణ విలువలు మాత్రమే, నిజమైన AI అంచనాలు కావు.")

st.markdown("### 💬 Feedback / మీ అభిప్రాయం")

if language == "English":
    feedback = st.radio(
        "Was this explanation easy to understand?",
        ["Yes", "Somewhat", "No"],
        key="sakhi_feedback"
    )
    if st.button("Submit feedback", key="feedback_submit"):
        st.session_state["sakhi_feedback_saved"] = feedback
        st.success("Thank you! Your feedback is recorded for this session.")
else:
    feedback = st.radio(
        "ఈ వివరణ మీకు సులభంగా అర్థమైందా?",
        ["అవును", "కొంతవరకు", "కాదు"],
        key="sakhi_feedback"
    )
    if st.button("అభిప్రాయాన్ని పంపండి", key="feedback_submit"):
        st.session_state["sakhi_feedback_saved"] = feedback
        st.success("ధన్యవాదాలు! ఈ సెషన్‌లో మీ అభిప్రాయం నమోదు చేయబడింది.")

