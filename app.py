
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Investment Robo Advisor",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Investment Robo-Advisor")
st.write("An educational investment risk assessment application.")

st.warning(
    "This application is for educational purposes only. "
    "It does not provide financial advice or execute trades."
)

st.header("1. Investment Information")

col1, col2 = st.columns(2)

with col1:
    goal = st.selectbox(
        "Investment Goal",
        [
            "Long-term Wealth Building",
            "Retirement",
            "Major Purchase",
            "Capital Preservation"
        ]
    )

    horizon = st.selectbox(
        "Investment Time Period",
        [
            "Less than 2 years",
            "2–5 years",
            "6–10 years",
            "More than 10 years"
        ]
    )

with col2:
    amount = st.number_input(
        "Investment Amount (PKR)",
        min_value=0,
        value=100000,
        step=10000
    )

    experience = st.selectbox(
        "Investment Experience",
        ["Beginner", "Some Experience", "Experienced"]
    )

st.header("2. Risk Assessment")

q1 = st.radio(
    "What would you do if your investment lost 15%?",
    [
        "Sell everything",
        "Sell some investments",
        "Wait and review",
        "Stay invested or invest more"
    ]
)

q2 = st.radio(
    "How much investment risk can you accept?",
    [
        "Very low risk",
        "Low risk",
        "Moderate risk",
        "High risk"
    ]
)

q3 = st.radio(
    "What is more important to you?",
    [
        "Protecting my money",
        "Mostly stable returns",
        "Balance between risk and growth",
        "Higher long-term growth"
    ]
)

score = (
    [1, 2, 3, 4][
        [
            "Sell everything",
            "Sell some investments",
            "Wait and review",
            "Stay invested or invest more"
        ].index(q1)
    ]
    +
    ["Very low risk", "Low risk", "Moderate risk", "High risk"].index(q2) + 1
    +
    [
        "Protecting my money",
        "Mostly stable returns",
        "Balance between risk and growth",
        "Higher long-term growth"
    ].index(q3) + 1
)

if horizon == "Less than 2 years":
    score = min(score, 5)
elif horizon == "2–5 years":
    score = min(score, 8)

st.header("3. Generate Investment Profile")

if st.button("Generate My Investment Profile"):

    if amount <= 0:
        st.error("Please enter an investment amount greater than zero.")
        st.stop()

    if horizon == "Less than 2 years":
        profile = "Short-Term / Capital Preservation"
        allocation = {
            "Cash": 60,
            "Bonds": 35,
            "Stocks": 5
        }

    elif score <= 5:
        profile = "Conservative"
        allocation = {
            "Cash": 40,
            "Bonds": 45,
            "Stocks": 15
        }

    elif score <= 8:
        profile = "Balanced"
        allocation = {
            "Cash": 15,
            "Bonds": 35,
            "Stocks": 50
        }

    else:
        profile = "Growth-Oriented"
        allocation = {
            "Cash": 5,
            "Bonds": 20,
            "Stocks": 75
        }

    st.success(f"Your Investment Profile: {profile}")

    st.write(f"**Investment Goal:** {goal}")
    st.write(f"**Experience:** {experience}")
    st.write(f"**Investment Amount:** PKR {amount:,.2f}")

    df = pd.DataFrame({
        "Asset Class": list(allocation.keys()),
        "Allocation (%)": list(allocation.values())
    })

    df["Investment Amount (PKR)"] = (
        df["Allocation (%)"] / 100 * amount
    )

    st.subheader("Recommended Sample Portfolio")
    st.dataframe(df, use_container_width=True)

    st.subheader("Portfolio Allocation Chart")
    st.bar_chart(
        df.set_index("Asset Class")["Allocation (%)"]
    )

    st.info(
        "These are illustrative educational allocations, "
        "not personalized investment recommendations. "
        "Investment values can rise or fall."
    )

st.divider()
st.caption("Investment Robo-Advisor | Streamlit Python Project")

