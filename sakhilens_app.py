import sqlite3
from pathlib import Path
from datetime import date

import pandas as pd
import streamlit as st


# ==========================================
# SAKHILENS: MAIN APPLICATION
# ==========================================

st.set_page_config(
    page_title="SakhiLens",
    page_icon="🌱",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "sakhilens.db"


# ==========================================
# DATABASE
# ==========================================

def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS electricity_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_name TEXT NOT NULL,
                business_type TEXT NOT NULL,
                entry_date TEXT NOT NULL,
                usage_kwh REAL NOT NULL,
                tariff REAL NOT NULL,
                notes TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_record(
    business_name,
    business_type,
    entry_date,
    usage_kwh,
    tariff,
    notes
):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO electricity_records
            (business_name, business_type, entry_date,
             usage_kwh, tariff, notes)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            business_name,
            business_type,
            entry_date.isoformat(),
            usage_kwh,
            tariff,
            notes
        ))


def load_records(business_name):
    with get_connection() as connection:
        return pd.read_sql_query(
            """
            SELECT id, business_name, business_type,
                   entry_date, usage_kwh, tariff, notes
            FROM electricity_records
            WHERE business_name = ?
            ORDER BY entry_date DESC, id DESC
            """,
            connection,
            params=(business_name,)
        )


initialize_database()


# ==========================================
# LANGUAGE
# ==========================================

language = st.sidebar.selectbox(
    "Language / భాష",
    ["English", "తెలుగు"]
)

telugu = language == "తెలుగు"


# ==========================================
# SIDEBAR: BUSINESS PROFILE
# ==========================================

st.sidebar.markdown("---")

st.sidebar.subheader(
    "మీ వ్యాపారం" if telugu else "Your Business"
)

business_name = st.sidebar.text_input(
    "వ్యాపారం పేరు" if telugu else "Business name",
    value="My Business"
).strip()

business_types = [
    "Tailoring shop",
    "Kirana shop",
    "Beauty parlour",
    "Home-based business",
    "Other"
]

business_type_labels = {
    "Tailoring shop": "కుట్టు దుకాణం",
    "Kirana shop": "కిరాణా దుకాణం",
    "Beauty parlour": "బ్యూటీ పార్లర్",
    "Home-based business": "ఇంటి ఆధారిత వ్యాపారం",
    "Other": "ఇతర"
}

business_type = st.sidebar.selectbox(
    "వ్యాపార రకం" if telugu else "Business type",
    business_types,
    format_func=(
        lambda item: business_type_labels[item]
        if telugu else item
    )
)


# ==========================================
# PAGE HEADER
# ==========================================

if telugu:
    st.title("🌱 సఖీలెన్స్")
    st.subheader("మీ వ్యాపార విద్యుత్ వినియోగాన్ని అర్థం చేసుకోండి")
    st.write(
        "విద్యుత్ వినియోగాన్ని నమోదు చేయండి, "
        "ఖర్చును అంచనా వేయండి, పాత రికార్డులను చూడండి."
    )
    st.info(
        "మీరు నమోదు చేసిన డేటాను ఈ అప్లికేషన్ ఉపయోగిస్తుంది. "
        "ఖర్చు అంచనా మాత్రమే; ఇది మీ అసలు బిల్లు కాదు."
    )
else:
    st.title("🌱 SakhiLens")
    st.subheader("Understand electricity usage in your business")
    st.write(
        "Record electricity usage, estimate costs, "
        "understand patterns, and review saved records."
    )
    st.info(
        "This application uses the information you enter. "
        "Cost figures are estimates, not your actual electricity bill."
    )


if not business_name:
    st.warning(
        "దయచేసి వ్యాపారం పేరు నమోదు చేయండి."
        if telugu else
        "Please enter a business name in the sidebar."
    )
    st.stop()


# ==========================================
# NAVIGATION
# ==========================================

page = st.sidebar.radio(
    "విభాగం" if telugu else "Navigate",
    [
        "Dashboard",
        "Add Reading",
        "History & Reports"
    ],
    format_func=(
        lambda item: {
            "Dashboard": "డాష్‌బోర్డ్",
            "Add Reading": "రీడింగ్ నమోదు",
            "History & Reports": "చరిత్ర మరియు నివేదికలు"
        }[item] if telugu else item
    )
)


# Load records belonging to the selected business
records = load_records(business_name)

if not records.empty:
    records["entry_date"] = pd.to_datetime(
        records["entry_date"],
        errors="coerce"
    )
    records["estimated_cost"] = (
        records["usage_kwh"] * records["tariff"]
    )


# ==========================================
# PAGE 1: DASHBOARD
# ==========================================

if page == "Dashboard":

    st.header(
        "📊 మీ విద్యుత్ డాష్‌బోర్డ్"
        if telugu else
        "📊 Your Electricity Dashboard"
    )

    if records.empty:
        st.info(
            "ఇంకా రికార్డులు లేవు. మొదట ఒక రీడింగ్ నమోదు చేయండి."
            if telugu else
            "No saved readings yet. Add your first reading to begin."
        )

    else:
        total_readings = len(records)
        total_usage = records["usage_kwh"].sum()
        total_cost = records["estimated_cost"].sum()
        average_usage = records["usage_kwh"].mean()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "మొత్తం రీడింగులు" if telugu else "Total Readings",
            f"{total_readings:,}"
        )

        col2.metric(
            "మొత్తం వినియోగం" if telugu else "Total Usage",
            f"{total_usage:.2f} kWh"
        )

        col3.metric(
            "సగటు వినియోగం" if telugu else "Average Usage",
            f"{average_usage:.2f} kWh"
        )

        col4.metric(
            "అంచనా ఖర్చు" if telugu else "Estimated Cost",
            f"₹{total_cost:,.2f}"
        )

        st.caption(
            "అన్ని తేదీల రికార్డుల మొత్తం. ఇది మీ విద్యుత్ బిల్లుతో సమానం కాకపోవచ్చు."
            if telugu else
            "Totals cover all saved readings for this business. "
            "They may not match your electricity bill."
        )

        st.markdown("---")

        st.subheader(
            "వినియోగ విధానం" if telugu else "Usage Pattern"
        )

        chart_records = records.dropna(
            subset=["entry_date"]
        ).sort_values("entry_date")

        if not chart_records.empty:
            chart = chart_records.set_index("entry_date")

            st.line_chart(
                chart["usage_kwh"],
                y_label="వినియోగం (kWh)" if telugu else "Usage (kWh)"
            )

                # Electricity cost trend chart
        cost_chart_records = records.dropna(
            subset=["entry_date"]
        ).sort_values("entry_date")

        if not cost_chart_records.empty:
            st.subheader(
                "💸 విద్యుత్ ఖర్చు విధానం"
                if telugu
                else "💸 Electricity Cost Trend"
            )

            cost_chart = cost_chart_records.set_index("entry_date")

            st.bar_chart(
                cost_chart["estimated_cost"],
                y_label=(
                    "అంచనా ఖర్చు (₹)"
                    if telugu
                    else "Estimated Cost (₹)"
                )
            )

            st.caption(
                "ఈ చార్ట్ మీరు నమోదు చేసిన వినియోగం మరియు ధర ఆధారంగా ఉంటుంది."
                if telugu
                else "This chart uses the usage and tariff values you entered."
            )

        st.subheader(
            "💡 మీకు ఉపయోగపడే సూచనలు"
            if telugu else
            "💡 Helpful Suggestions"
        )

        latest_usage = records.iloc[0]["usage_kwh"]

        if len(records) >= 2:
            previous_records = records.iloc[1:]
            previous_average = previous_records["usage_kwh"].mean()

            if latest_usage > previous_average * 1.20:
                st.warning(
                    "తాజా రీడింగ్ గత రికార్డుల సగటు కంటే 20% పైగా ఉంది. "
                    "పని గంటలు, ఉపయోగించిన పరికరాలు, రీడింగ్‌ను పరిశీలించండి."
                    if telugu else
                    "Your latest reading is more than 20% above the average "
                    "of earlier saved readings. Check operating hours, "
                    "appliances used, and the recorded reading."
                )

            elif latest_usage < previous_average * 0.80:
                st.success(
                    "తాజా రీడింగ్ గత రికార్డుల సగటు కంటే తక్కువగా ఉంది. "
                    "పని గంటలు మరియు పరికరాల వినియోగాన్ని పోల్చండి."
                    if telugu else
                    "Your latest reading is below the average of earlier "
                    "saved readings. Compare operating hours and appliance use."
                )

            else:
                st.info(
                    "తాజా రీడింగ్ గత రికార్డుల సగటుకు దగ్గరగా ఉంది."
                    if telugu else
                    "Your latest reading is close to the average "
                    "of earlier saved readings."
                )

        else:
            st.info(
                "వినియోగ విధానాన్ని పోల్చడానికి మరిన్ని రీడింగులను నమోదు చేయండి."
                if telugu else
                "Add more readings to compare usage patterns over time."
            )

        business_tips = {
            "Tailoring shop": (
                "Check sewing-machine switches and use task lighting where practical."
            ),
            "Kirana shop": (
                "Check refrigerator door seals and switch off unnecessary lights."
            ),
            "Beauty parlour": (
                "Switch off idle dryers and other equipment when safe to do so."
            ),
            "Home-based business": (
                "Track work-equipment usage separately from household electricity where possible."
            ),
            "Other": (
                "Review operating hours and switch off equipment that is not needed."
            ),
        }

        telugu_business_tips = {
            "Tailoring shop": (
                "అవసరం లేనప్పుడు కుట్టు మిషన్ స్విచ్ ఆఫ్ చేయండి. అవసరమైన చోట పని లైటింగ్ ఉపయోగించండి."
            ),
            "Kirana shop": (
                "ఫ్రిజ్ తలుపు సరిగా మూసుకుపోతుందో చూడండి. అవసరం లేని లైట్లను ఆఫ్ చేయండి."
            ),
            "Beauty parlour": (
                "ఉపయోగంలో లేని హెయిర్ డ్రయ్యర్లు మరియు ఇతర పరికరాలను సురక్షితంగా ఉన్నప్పుడు ఆఫ్ చేయండి."
            ),
            "Home-based business": (
                "వీలైతే వ్యాపార పరికరాల విద్యుత్ వినియోగాన్ని ఇంటి ఇతర వినియోగం నుంచి వేరుగా నమోదు చేయండి."
            ),
            "Other": (
                "పని గంటలను పరిశీలించండి. అవసరం లేని పరికరాలను ఆఫ్ చేయండి."
            ),
        }

        st.subheader(
            "🌷 మీ వ్యాపారానికి ప్రత్యేక సూచనలు"
            if telugu
            else "🌷 Suggestions for Your Business"
        )
                # Compare the latest estimated cost with earlier records
        if len(records) >= 2:
            latest_cost = records.iloc[0]["estimated_cost"]
            previous_average_cost = records.iloc[1:]["estimated_cost"].mean()

            st.subheader(
                "💰 ఖర్చు పోలిక"
                if telugu
                else "💰 Electricity Cost Comparison"
            )

            if previous_average_cost > 0:
                change_percent = (
                    (latest_cost - previous_average_cost)
                    / previous_average_cost
                ) * 100

                if change_percent > 20:
                    st.warning(
                        f"తాజా అంచనా ఖర్చు {change_percent:.1f}% పెరిగింది."
                        if telugu
                        else f"Your latest estimated cost is {change_percent:.1f}% higher than the average of earlier records."
                    )
                elif change_percent < -20:
                    st.success(
                        "తాజా అంచనా ఖర్చు గత సగటు కంటే 20% కంటే ఎక్కువ తగ్గింది."
                        if telugu
                        else "Your latest estimated cost is more than 20% below the average of earlier records."
                    )
                else:
                    st.info(
                        "తాజా ఖర్చు గత రికార్డుల సగటుకు దగ్గరగా ఉంది."
                        if telugu
                        else "Your latest estimated cost is close to the average of earlier records."
                    )
            else:
                st.info(
                    "ఖర్చును పోల్చడానికి గత రికార్డుల్లో సానుకూల ఖర్చు అవసరం."
                    if telugu
                    else "A previous record with a positive estimated cost is needed for comparison."
                )

        selected_tips = telugu_business_tips if telugu else business_tips
        st.info(selected_tips.get(business_type, selected_tips["Other"]))

        st.caption(
            "ఇవి సాధారణ సూచనలు మాత్రమే; పొదుపు హామీ కాదు."
            if telugu
            else "These are general suggestions, not guaranteed savings."
        )


# ==========================================
# PAGE 2: ADD READING
# ==========================================


elif page == "Add Reading":

    st.header(
        "➕ విద్యుత్ రీడింగ్ నమోదు"
        if telugu else
        "➕ Add Electricity Reading"
    )

    st.write(
        "మీటర్ లేదా మీకు అందుబాటులో ఉన్న రికార్డు ఆధారంగా "
        "ఆ రోజు వినియోగాన్ని నమోదు చేయండి."
        if telugu else
        "Enter the electricity used for the selected day, "
        "using your meter or another reliable record."
    )

    with st.form("electricity_entry_form"):

        # Reading date
        entry_date = st.date_input(
            "తేదీ" if telugu else "Reading date",
            value=date.today(),
            max_value=date.today()
        )

        # Electricity usage
        usage_kwh = st.number_input(
            "విద్యుత్ వినియోగం (kWh)"
            if telugu else
            "Electricity used (kWh)",
            min_value=0.0,
            max_value=100000.0,
            value=5.0,
            step=0.5,
            help=(
                "ఆ రోజు ఉపయోగించిన విద్యుత్ యూనిట్లను నమోదు చేయండి."
                if telugu else
                "Enter the electricity used during the selected day."
            )
        )

        # Electricity tariff
        tariff = st.number_input(
            "ఒక kWh ధర (₹)"
            if telugu else
            "Tariff per kWh (₹)",
            min_value=0.0,
            max_value=1000.0,
            value=8.0,
            step=0.5,
            help=(
                "మీ విద్యుత్ బిల్లులోని యూనిట్ ధరను నమోదు చేయండి."
                if telugu else
                "Enter the electricity price per unit."
            )
        )

        # Optional notes
        notes = st.text_area(
            "గమనికలు (ఐచ్ఛికం)"
            if telugu else
            "Notes (optional)",
            max_chars=500,
            placeholder=(
                "ఈ రోజు ఉపయోగించిన పరికరాలు"
                if telugu else
                "For example: sewing machine used for 6 hours"
            )
        )

        st.caption(
            "గమనిక: వినియోగం మరియు ధర రెండూ సున్నా కంటే ఎక్కువగా ఉండాలి."
            if telugu else
            "Note: Both usage and tariff must be greater than zero."
        )

        submitted = st.form_submit_button(
            "రీడింగ్ సేవ్ చేయండి"
            if telugu else
            "Save Reading",
            type="primary"
        )

        if submitted:

            # Validation 1: Business name
            if not business_name or not business_name.strip():

                st.error(
                    "దయచేసి వ్యాపారం పేరును నమోదు చేయండి."
                    if telugu else
                    "Please enter a business name."
                )

            # Validation 2: Electricity usage
            elif usage_kwh <= 0:

                st.error(
                    "వినియోగం సున్నా కంటే ఎక్కువగా నమోదు చేయండి."
                    if telugu else
                    "Enter electricity usage greater than zero."
                )

            # Validation 3: Tariff
            elif tariff <= 0:

                st.error(
                    "సరైన విద్యుత్ ధరను నమోదు చేయండి."
                    if telugu else
                    "Enter a tariff greater than zero."
                )

            # Validation 4: Future date
            elif entry_date > date.today():

                st.error(
                    "భవిష్యత్తు తేదీని ఎంచుకోకండి."
                    if telugu else
                    "A future reading date is not allowed."
                )

            else:

                # Calculate estimated electricity cost
                estimated_cost = usage_kwh * tariff

                # Save the reading using the existing database function
                save_record(
                    business_name,
                    business_type,
                    entry_date,
                    usage_kwh,
                    tariff,
                    notes.strip()
                )

                st.success(
                    "రీడింగ్ విజయవంతంగా సేవ్ అయింది!"
                    if telugu else
                    "Reading saved successfully!"
                )

                # Display the estimated cost
                st.metric(
                    "అంచనా ఖర్చు"
                    if telugu else
                    "Estimated Electricity Cost",
                    f"₹{estimated_cost:.2f}"
                )

                st.caption(
                    "ఈ ఖర్చు వినియోగం × మీరు నమోదు చేసిన ధర ఆధారంగా లెక్కించబడింది. "
                    "పన్నులు, స్థిర ఛార్జీలు మరియు ఇతర బిల్లు సర్దుబాట్లు ఇందులో లేవు."
                    if telugu else
                    "Calculated as usage × the tariff you entered. "
                    "Taxes, fixed charges, and other bill adjustments are excluded."
                )


# ==========================================
# PAGE 3: HISTORY AND REPORTS
# ==========================================



# ==========================================
# PAGE 3: HISTORY AND REPORTS
# ==========================================

elif page == "History & Reports":

    st.header(
        "📁 రికార్డులు మరియు నివేదికలు"
        if telugu else
        "📁 History & Reports"
    )

    if records.empty:
        st.info(
            "చూపించడానికి రికార్డులు లేవు."
            if telugu else
            "No saved records to display yet."
        )

    else:
        report = records.copy()

        st.subheader(
            "📅 రికార్డులను తేదీ ప్రకారం ఫిల్టర్ చేయండి"
            if telugu
            else "📅 Filter Records by Date"
        )

        period = st.selectbox(
            "కాల వ్యవధి" if telugu else "Select Period",
            [
                "All Records",
                "Last 7 Days",
                "Last 30 Days",
                "This Month",
            ],
            format_func=lambda item: {
                "All Records": "అన్ని రికార్డులు",
                "Last 7 Days": "గత 7 రోజులు",
                "Last 30 Days": "గత 30 రోజులు",
                "This Month": "ఈ నెల",
            }[item] if telugu else item,
        )

        report["entry_date"] = pd.to_datetime(
            report["entry_date"], errors="coerce"
        )

        today = pd.Timestamp(date.today())

        if period == "Last 7 Days":
            start_date = today - pd.Timedelta(days=6)
            report = report[
                (report["entry_date"] >= start_date)
                & (
                    report["entry_date"]
                    < today + pd.Timedelta(days=1)
                )
            ]

        elif period == "Last 30 Days":
            start_date = today - pd.Timedelta(days=29)
            report = report[
                (report["entry_date"] >= start_date)
                & (
                    report["entry_date"]
                    < today + pd.Timedelta(days=1)
                )
            ]

        elif period == "This Month":
            report = report[
                (report["entry_date"].dt.year == today.year)
                & (report["entry_date"].dt.month == today.month)
            ]

        if report.empty:
            st.info(
                "ఈ కాలానికి రికార్డులు లేవు."
                if telugu
                else "No records found for the selected period."
            )

        else:
            # Summary of filtered records
            st.subheader(
                "📊 ఎంపిక చేసిన రికార్డుల సారాంశం"
                if telugu
                else "📊 Summary of Filtered Records"
            )

            total_readings = len(report)
            total_usage = report["usage_kwh"].sum()
            total_cost = report["estimated_cost"].sum()
            average_usage = report["usage_kwh"].mean()

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "మొత్తం రీడింగులు"
                    if telugu else "Total Readings",
                    total_readings,
                )

                st.metric(
                    "మొత్తం వినియోగం (kWh)"
                    if telugu else "Total Usage (kWh)",
                    f"{total_usage:.2f}",
                )

            with col2:
                st.metric(
                    "సగటు వినియోగం (kWh)"
                    if telugu else "Average Usage (kWh)",
                    f"{average_usage:.2f}",
                )

                st.metric(
                    "అంచనా ఖర్చు (₹)"
                    if telugu else "Estimated Cost (₹)",
                    f"₹{total_cost:.2f}",
                )

            # Display filtered records
            display_report = report.copy()
            display_report["entry_date"] = (
                display_report["entry_date"].dt.strftime("%Y-%m-%d")
            )

            st.dataframe(
                display_report[
                    [
                        "entry_date",
                        "business_type",
                        "usage_kwh",
                        "tariff",
                        "estimated_cost",
                        "notes",
                    ]
                ].rename(
                    columns={
                        "entry_date": "Date",
                        "business_type": "Business Type",
                        "usage_kwh": "Usage (kWh)",
                        "tariff": "Tariff (₹/kWh)",
                        "estimated_cost": "Estimated Cost (₹)",
                        "notes": "Notes",
                    }
                ),
                use_container_width=True,
                hide_index=True,
            )

            # Download filtered records as CSV
            csv_data = display_report.to_csv(
                index=False
            ).encode("utf-8-sig")

            st.download_button(
                label=(
                    "📥 నివేదిక డౌన్‌లోడ్ చేయండి"
                    if telugu
                    else "📥 Download CSV Report"
                ),
                data=csv_data,
                file_name="SakhiLens_Electricity_Report.csv",
                mime="text/csv",
            )

            # Delete an individual reading safely
            st.markdown("---")

            st.subheader(
                "🗑️ రికార్డును తొలగించండి"
                if telugu
                else "🗑️ Delete an Incorrect Reading"
            )

            record_labels = {
                int(row["id"]): (
                    f'{row["entry_date"].strftime("%Y-%m-%d")} | '
                    f'{row["business_type"]} | '
                    f'{row["usage_kwh"]} kWh'
                )
                for _, row in report.iterrows()
            }

            selected_record_id = st.selectbox(
                "తొలగించాల్సిన రికార్డు"
                if telugu
                else "Select a reading to delete",
                options=list(record_labels.keys()),
                format_func=lambda record_id: record_labels[
                    record_id
                ],
                key="delete_reading_selector",
            )

            confirm_delete = st.checkbox(
                "ఈ రికార్డును తొలగించాలనుకుంటున్నాను."
                if telugu
                else "I confirm that I want to delete this reading.",
                key="confirm_delete_reading",
            )

            if st.button(
                "🗑️ రికార్డును తొలగించండి"
                if telugu
                else "🗑️ Delete Selected Reading",
                type="secondary",
            ):
                if not confirm_delete:
                    st.warning(
                        "దయచేసి తొలగింపును నిర్ధారించండి."
                        if telugu
                        else "Please confirm before deleting."
                    )

                else:
                    with get_connection() as connection:
                        cursor = connection.execute(
                            """
                            DELETE FROM electricity_records
                            WHERE id = ? AND business_name = ?
                            """,
                            (
                                int(selected_record_id),
                                business_name,
                            ),
                        )

                    if cursor.rowcount == 1:
                        st.success(
                            "రికార్డు విజయవంతంగా తొలగించబడింది."
                            if telugu
                            else "Reading deleted successfully."
                        )
                        st.rerun()

                    else:
                        st.warning(
                            "రికార్డు కనుగొనబడలేదు."
                            if telugu
                            else "The selected reading was not found."
                        )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.caption(
    "SakhiLens | మహిళల చిన్న వ్యాపారాల కోసం విద్యుత్ అవగాహన నమూనా"
    if telugu else
    "SakhiLens | Electricity Awareness Prototype for Women in Small Businesses"
)

