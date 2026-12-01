                #                               streamlit code
import streamlit as st
import requests

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Bank Churn Prediction",
    page_icon="🏦",
    layout="wide"
)

url = "http://127.0.0.1:8000/prediction/"

# ================= CUSTOM CSS =================

st.markdown("""
<style>

.stApp {
    background-color: #F4F5F0;
}
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.header {
    background: linear-gradient(120deg, #3A4A51, #4A675A);
    padding: 35px;
    border-radius: 18px;
    color: white;
    text-align: center;
    margin-bottom: 30px;
}

.header h1 {
    font-size: 36px;
    font-weight: 700;
    margin-bottom: 8px;
}

.header p {
    font-size: 16px;
    color: #E0E6DD;
}

.section {
    background-color: #3A4A51;
    padding: 14px 20px;
    border-radius: 10px;
    color: white;
    font-size: 19px;
    font-weight: 600;
    margin: 20px 0;
}

div[data-testid="stForm"] {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #DDE2D8;
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background-color: #4A675A;
    color: white;
    border-radius: 10px;
    border: none;
    height: 50px;
    font-size: 17px;
    font-weight: 600;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #3A4A51;
    color: white;
}

.result-card {
    padding: 28px;
    border-radius: 16px;
    text-align: center;
    margin-top: 25px;
    background-color: white;
    border: 2px solid #ACB5A0;
}

.churn {
    color: #A94442;
}

.existing {
    color: #4A675A;
}

.metric-card {
    background-color: #E9EDE5;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
}

.footer {
    text-align: center;
    color: #718078;
    margin-top: 40px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ================= HEADER =================

st.markdown("""
<div class="header">
    <h1>🏦 Customer Churn Prediction</h1>
    <p>Bank Customer Analytics & Machine Learning Prediction System</p>
</div>
""", unsafe_allow_html=True)


# ================= CUSTOMER FORM =================

st.markdown("""
<div class="section">
    📊 Transaction Information
</div>
""", unsafe_allow_html=True)

with st.form("Customer Form"):

    col1, col2 = st.columns(2)

    with col1:

        Total_Trans_ct = st.number_input(
            "Total Transactions Count",
            min_value=10,
            max_value=200,
            value=50,
            step=1
        )

        Total_Trans_Amt = st.number_input(
            "Total Transactions Amount",
            min_value=510,
            max_value=20000,
            value=4000,
            step=100
        )

        Total_Amt_Chng_Q4_Q1 = st.number_input(
            "Total Amount Change (Q4/Q1)",
            min_value=0.0,
            max_value=4.0,
            value=0.70,
            step=0.01,
            format="%.2f"
        )

    with col2:

        Total_Ct_Chng_Q4_Q1 = st.number_input(
            "Total Count Change (Q4/Q1)",
            min_value=0.0,
            max_value=4.0,
            value=0.70,
            step=0.01,
            format="%.2f"
        )

        Total_Revolving_Bal = st.number_input(
            "Total Revolving Balance",
            min_value=0,
            max_value=3000,
            value=1200,
            step=100
        )

        Avg_Utilization_Ratio = st.number_input(
            "Average Utilization Ratio",
            min_value=0.0,
            max_value=0.999,
            value=0.30,
            step=0.01,
            format="%.3f"
        )

    st.markdown("""
    <div class="section">
        💳 Customer Relationship & Credit
    </div>
    """, unsafe_allow_html=True)

    col3, col4 = st.columns(2)

    with col3:

        Total_Relationship_Count = st.number_input(
            "Total Relationship Count",
            min_value=1,
            max_value=7,
            value=3,
            step=1
        )

        Credit_Limit = st.number_input(
            "Credit Limit",
            min_value=1438,
            max_value=40000,
            value=10000,
            step=500
        )

    with col4:

        Months_Inactive_12_mon = st.number_input(
            "Months Inactive (Last 12 Months)",
            min_value=0,
            max_value=7,
            value=2,
            step=1
        )

        Contacts_Count_12_mon = st.number_input(
            "Contacts Count (Last 12 Months)",
            min_value=0,
            max_value=67,
            value=2,
            step=1
        )

    st.markdown("<br>", unsafe_allow_html=True)

    submitted = st.form_submit_button(
        "🔍 Predict Customer Churn",
        use_container_width=True
    )


# ================= PREDICTION =================

if submitted:

    payload = {
        "Total_Trans_Ct": Total_Trans_ct,
        "Total_Trans_Amt": Total_Trans_Amt,
        "Total_Relationship_Count": Total_Relationship_Count,
        "Total_Revolving_Bal": Total_Revolving_Bal,
        "Months_Inactive_12_mon": Months_Inactive_12_mon,
        "Total_Amt_Chng_Q4_Q1": Total_Amt_Chng_Q4_Q1,
        "Total_Ct_Chng_Q4_Q1": Total_Ct_Chng_Q4_Q1,
        "Contacts_Count_12_mon": Contacts_Count_12_mon,
        "Credit_Limit": Credit_Limit,
        "Avg_Utilization_Ratio": Avg_Utilization_Ratio
    }

    with st.spinner("Analyzing customer data..."):

        try:

            response = requests.post(
                url,
                json=payload,
                timeout=30
            )

            response.raise_for_status()

            result = response.json()

            prediction = result["prediction"][0]

            churn_probability = float(prediction[0])
            existing_probability = float(prediction[1])

            # ================= RESULT =================

            st.markdown("---")

            st.markdown(
                "<div class='section'>📈 Prediction Results</div>",
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)

            with col1:
                st.markdown(
                    f"""
                    <div class="metric-card">
                        <h4>Churn Probability</h4>
                        <h2 style="color:#A94442;">
                            {churn_probability:.2%}
                        </h2>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with col2:
                st.markdown(
                    f"""
                    <div class="metric-card">
                        <h4>Existing Customer Probability</h4>
                        <h2 style="color:#4A675A;">
                            {existing_probability:.2%}
                        </h2>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            # ================= FINAL MESSAGE =================

            if churn_probability > existing_probability:

                st.markdown(
                    f"""
                    <div class="result-card">
                        <h1>⚠️ High Churn Risk</h1>
                        <h2 class="churn">
                            Customer Likely to Leave
                        </h2>
                        <p>
                            The machine learning model predicts
                            that this customer is more likely to
                            leave the bank.
                        </p>
                        <h3>Churn Probability: {churn_probability:.2%}</h3>
                        <p>
                            Recommendation: Consider targeted
                            retention strategies and personalized
                            offers to improve customer loyalty.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    f"""
                    <div class="result-card">
                        <h1>✅ Low Churn Risk</h1>
                        <h2 class="existing">
                            Customer Likely to Stay
                        </h2>
                        <p>
                            The machine learning model predicts
                            that this customer is more likely to
                            remain with the bank.
                        </p>
                        <h3>Retention Probability: {existing_probability:.2%}</h3>
                        <p>
                            Recommendation: Continue providing
                            excellent customer service to maintain
                            customer satisfaction and loyalty.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "❌ Cannot connect to the prediction API. "
                "Please make sure your FastAPI server is running."
            )

        except requests.exceptions.Timeout:

            st.error(
                "⏳ The prediction request timed out. Please try again."
            )

        except (requests.exceptions.RequestException,
                KeyError, IndexError, TypeError, ValueError):

            st.error(
                "❌ Something went wrong while processing the prediction. "
                "Please check the API response  or there is an Error in the Entered Data."
            )


# ================= FOOTER =================

st.markdown("""
<div class="footer">
    Bank Customer Churn Prediction System |
    Powered by Machine Learning
</div>
""", unsafe_allow_html=True)
