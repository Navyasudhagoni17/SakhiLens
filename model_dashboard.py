
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="SakhiLens",
    page_icon="🌱",
    layout="wide"
)


@st.cache_resource
def load_model():
    return joblib.load("sakhi_load_model.pkl")


@st.cache_data
def load_data():
    return pd.read_csv("Steel_industry_data.csv")


model = load_model()
df = load_data()

language = st.sidebar.selectbox(
    "Language / భాష",
    ["English", "తెలుగు"]
)

telugu = language == "తెలుగు"


# -------------------------------
# PAGE TITLE AND INTRODUCTION
# -------------------------------

if telugu:
    st.title("🌱 సఖీలెన్స్")
    st.subheader("విద్యుత్ లోడ్‌ను సులభంగా అర్థం చేసుకోండి")
    st.write(
        "విద్యుత్ వివరాలను నమోదు చేసి, మోడల్ ఫలితాన్ని చూడండి."
    )
    st.info(
        "ఈ మోడల్ పరిశ్రమ విద్యుత్ డేటాపై శిక్షణ పొందింది. "
        "ఇది విద్యుత్ బిల్లు తగ్గుతుందని నిర్ధారించదు."
    )
else:
    st.title("🌱 SakhiLens")
    st.subheader("Understand electricity load in simple words")
    st.write(
        "Enter electricity details to see the machine-learning model's classification."
    )
    st.info(
        "This model was trained on industrial electricity data. "
        "Its output does not prove that electricity bills will decrease."
    )


# -------------------------------
# ELECTRICITY INPUTS
# -------------------------------

st.markdown("---")

st.header(
    "⚡ విద్యుత్ వివరాలు"
    if telugu else
    "⚡ Electricity Details"
)

st.write(
    "క్రింద ఉన్న విలువలను మార్చండి."
    if telugu else
    "Adjust the values below. Initial values come from the dataset."
)

numeric_features = [
    "Usage_kWh",
    "Lagging_Current_Reactive.Power_kVarh",
    "Leading_Current_Reactive_Power_kVarh",
    "CO2(tCO2)",
    "Lagging_Current_Power_Factor",
    "Leading_Current_Power_Factor",
    "NSM"
]

labels = {
    "Usage_kWh": (
        "విద్యుత్ వినియోగం (kWh)"
        if telugu else "Electricity usage (kWh)"
    ),
    "Lagging_Current_Reactive.Power_kVarh":
        "Lagging reactive power (kVarh)",
    "Leading_Current_Reactive_Power_kVarh":
        "Leading reactive power (kVarh)",
    "CO2(tCO2)": "CO₂ emissions (tCO₂)",
    "Lagging_Current_Power_Factor": "Lagging power factor",
    "Leading_Current_Power_Factor": "Leading power factor",
    "NSM": (
        "అర్ధరాత్రి నుంచి సెకన్లు (NSM)"
        if telugu else "Seconds from midnight (NSM)"
    )
}

inputs = {}

col1, col2 = st.columns(2)

for index, feature in enumerate(numeric_features):
    source = df[feature]

    minimum = float(source.min())
    maximum = float(source.max())
    default = float(source.median())

    with (col1 if index % 2 == 0 else col2):
        inputs[feature] = st.number_input(
            labels[feature],
            min_value=minimum,
            max_value=maximum,
            value=default,
            key=feature
        )


# -------------------------------
# CATEGORICAL INPUTS
# -------------------------------

categorical_features = [
    "WeekStatus",
    "Day_of_week"
]

for feature in categorical_features:
    options = sorted(
        df[feature].dropna().unique().tolist()
    )

    if telugu:
        display_label = (
            "వారం రకం"
            if feature == "WeekStatus"
            else "వారం రోజు"
        )
    else:
        display_label = (
            "Week status"
            if feature == "WeekStatus"
            else "Day of the week"
        )

    inputs[feature] = st.selectbox(
        display_label,
        options,
        key=feature
    )


# -------------------------------
# PREDICTION AND EXPLANATION
# -------------------------------

if st.button(
    "లోడ్ రకాన్ని వర్గీకరించండి"
    if telugu else
    "Classify Load Type",
    type="primary"
):
    input_df = pd.DataFrame([inputs])

    prediction = model.predict(input_df)[0]

    st.markdown("---")

    st.subheader(
        "మోడల్ ఫలితం"
        if telugu else
        "Model Result"
    )

    translations = {
        "Light_Load": "తక్కువ లోడ్",
        "Medium_Load": "మధ్యస్థ లోడ్",
        "Maximum_Load": "గరిష్ఠ లోడ్"
    }

    result = (
        translations.get(prediction, prediction)
        if telugu else prediction
    )

    st.success(
        f"అంచనా లోడ్ రకం: {result}"
        if telugu else
        f"Predicted load category: {result}"
    )

    # General result explanation
    if telugu:
        st.write(
            "ఇది మీరు నమోదు చేసిన విలువల ఆధారంగా "
            "మోడల్ ఇచ్చిన వర్గీకరణ మాత్రమే. "
            "ఇది భవిష్యత్తు విద్యుత్ వినియోగం లేదా "
            "విద్యుత్ ఖర్చులను అంచనా వేయదు."
        )
    else:
        st.write(
            "This is the model's classification for the values entered. "
            "It is not a forecast of future usage or electricity costs."
        )

    # NEW: Simple explanation for each category
    st.markdown("### " + (
        "💡 సులభమైన వివరణ"
        if telugu else
        "💡 Simple Explanation"
    ))

    if prediction == "Light_Load":
        explanation_en = (
            "The model classified this reading as Light Load. "
            "Review the actual electricity readings to understand "
            "the usage pattern."
        )

        explanation_te = (
            "ఈ రీడింగ్‌ను మోడల్ తక్కువ లోడ్‌గా వర్గీకరించింది. "
            "వినియోగ విధానాన్ని అర్థం చేసుకోవడానికి "
            "నమోదైన విద్యుత్ రీడింగులను పరిశీలించండి."
        )

    elif prediction == "Medium_Load":
        explanation_en = (
            "The model classified this reading as Medium Load. "
            "Compare it with other readings to understand "
            "the usage pattern."
        )

        explanation_te = (
            "ఈ రీడింగ్‌ను మోడల్ మధ్యస్థ లోడ్‌గా వర్గీకరించింది. "
            "వినియోగ విధానాన్ని అర్థం చేసుకోవడానికి "
            "ఇతర రీడింగులతో పోల్చండి."
        )

    else:
        explanation_en = (
            "The model classified this reading as Maximum Load. "
            "Review the recorded values and operating conditions "
            "before making decisions."
        )

        explanation_te = (
            "ఈ రీడింగ్‌ను మోడల్ గరిష్ఠ లోడ్‌గా వర్గీకరించింది. "
            "నిర్ణయాలు తీసుకునే ముందు నమోదైన విలువలను "
            "మరియు పనిచేసిన పరిస్థితులను పరిశీలించండి."
        )

    st.info(
        explanation_te if telugu else explanation_en
    )

    # Downloadable prediction report
    report = pd.DataFrame([{
        "Project": "SakhiLens",
        "Predicted_Load_Category": prediction,
        "Electricity_Usage_kWh": inputs["Usage_kWh"],
        "Week_Status": inputs["WeekStatus"],
        "Day_of_Week": inputs["Day_of_week"],
        "Explanation": explanation_te if telugu else explanation_en,
        "Note": (
            "Classification based on entered values; "
            "not a forecast of future usage or electricity costs."
        )
    }])

    st.download_button(
        label=(
            "📥 నివేదికను డౌన్‌లోడ్ చేయండి"
            if telugu else
            "📥 Download Prediction Report"
        ),
        data=report.to_csv(index=False).encode("utf-8-sig"),
        file_name="SakhiLens_Prediction_Report.csv",
        mime="text/csv"
    )


    st.caption(
        "గమనిక: ఈ వర్గీకరణ విద్యుత్ బిల్లు తగ్గుతుందని "
        "నిర్ధారించదు."
        if telugu else
        "Note: This classification does not guarantee electricity bill savings."
    )


# -------------------------------
# UNDERSTANDING QUIZ
# -------------------------------

st.markdown("---")

st.subheader(
    "🧠 మీరు అర్థం చేసుకున్నారా?"
    if telugu else
    "🧠 Understanding Check"
)

if telugu:
    answer = st.radio(
        "ఈ ఫలితం ఏమి సూచిస్తుంది?",
        [
            "విద్యుత్ బిల్లు ఖచ్చితంగా తగ్గుతుంది",
            "నమోదు చేసిన విలువలకు మోడల్ ఇచ్చిన లోడ్ వర్గం"
        ],
        key="understanding_check"
    )

    if st.button("సమాధానం తనిఖీ చేయండి"):
        if answer == "నమోదు చేసిన విలువలకు మోడల్ ఇచ్చిన లోడ్ వర్గం":
            st.success(
                "సరైన సమాధానం! మీరు ఫలితాన్ని అర్థం చేసుకున్నారు."
            )
        else:
            st.info(
                "ఈ ఫలితం లోడ్ వర్గాన్ని మాత్రమే సూచిస్తుంది."
            )

else:
    answer = st.radio(
        "What does the result tell you?",
        [
            "The electricity bill will definitely decrease",
            "The model's load category for the entered values"
        ],
        key="understanding_check"
    )

    if st.button("Check answer"):
        if answer == "The model's load category for the entered values":
            st.success(
                "Correct! You understood the result."
            )
        else:
            st.info(
                "The model classifies load; it cannot guarantee bill savings."
            )


# -------------------------------
# FOOTER
# -------------------------------

# -------------------------------
# ELECTRICITY DATA VISUALIZATION
# -------------------------------

st.markdown("---")

st.header(
    "📊 విద్యుత్ వినియోగ విశ్లేషణ"
    if telugu else
    "📊 Electricity Usage Insights"
)

st.write(
    "నిజమైన డేటాలోని విద్యుత్ వినియోగ విధానాలను చూడండి."
    if telugu else
    "Explore electricity usage patterns from the research dataset."
)

# Dataset Summary Cards

st.subheader(
    "📌 డేటా సారాంశం"
    if telugu else
    "📌 Dataset Summary"
)

metric1, metric2, metric3 = st.columns(3)

with metric1:
    st.metric(
        "మొత్తం రీడింగులు" if telugu else "Total Readings",
        f"{len(df):,}"
    )

with metric2:
    st.metric(
        "సగటు వినియోగం (kWh)" if telugu else "Average Usage (kWh)",
        f"{df['Usage_kWh'].mean():.2f}"
    )

with metric3:
    st.metric(
        "గరిష్ఠ నమోదు (kWh)" if telugu else "Highest Recorded Usage (kWh)",
        f"{df['Usage_kWh'].max():.2f}"
    )


# Chart 1: Average usage by load category
average_usage = (
    df.groupby("Load_Type")["Usage_kWh"]
    .mean()
    .sort_values(ascending=False)
)

st.subheader(
    "లోడ్ రకం ఆధారంగా సగటు వినియోగం"
    if telugu else
    "Average Usage by Load Category"
)

st.bar_chart(
    average_usage,
    x_label="Load Type",
    y_label="Average Usage (kWh)"
)

# Chart 2: Electricity usage over time
st.subheader(
    "కాలక్రమంలో విద్యుత్ వినియోగం"
    if telugu else
    "Electricity Usage Over Time"
)

chart_data = df[["date", "Usage_kWh"]].copy()

chart_data["date"] = pd.to_datetime(
    chart_data["date"],
    format="%d/%m/%Y %H:%M",
    errors="coerce"
)

chart_data = (
    chart_data.dropna()
    .sort_values("date")
    .tail(200)
    .set_index("date")
)

st.line_chart(
    chart_data["Usage_kWh"],
    x_label="Date and Time",
    y_label="Usage (kWh)"
)

st.caption(
    "ఈ చార్టులు పరిశోధన డేటాను చూపిస్తాయి; "
    "ఇవి భవిష్యత్తు వినియోగాన్ని అంచనా వేయవు."
    if telugu else
    "These charts show recorded research data, not a forecast of future usage."
)


st.markdown("---")

st.caption(
    "SakhiLens | పరిశోధన నమూనా"
    if telugu else
    "SakhiLens | Research Prototype"
)
