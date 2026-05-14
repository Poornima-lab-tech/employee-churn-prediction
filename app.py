import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Employee Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

h1, h2, h3 {
    color: #0f172a;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    border: none;
}

.metric-box {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 Employee Churn")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Dashboard", "Prediction", "About"]
)

# ---------------- SAMPLE DATA ----------------
np.random.seed(42)

employees = 400

df = pd.DataFrame({
    "Age": np.random.randint(20, 60, employees),
    "Salary": np.random.randint(25000, 120000, employees),
    "Satisfaction": np.random.uniform(0, 1, employees),
    "Overtime": np.random.randint(0, 2, employees),
    "Experience": np.random.randint(1, 20, employees)
})

# Churn logic
df["Churn"] = np.where(
    (df["Satisfaction"] < 0.4) | (df["Overtime"] == 1),
    1,
    0
)

# ---------------- MODEL ----------------
X = df[["Age", "Salary", "Satisfaction", "Overtime", "Experience"]]
y = df["Churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

# ---------------- HOME PAGE ----------------
if page == "Home":

    st.title("📊 Employee Churn Prediction System")

    st.write(
        "AI-powered HR analytics system to predict employee attrition."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="metric-box">
                <h2>{len(df)}</h2>
                <p>Total Employees</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        churn_rate = round(df["Churn"].mean() * 100, 2)

        st.markdown(
            f"""
            <div class="metric-box">
                <h2>{churn_rate}%</h2>
                <p>Churn Rate</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-box">
                <h2>{round(accuracy*100,2)}%</h2>
                <p>Model Accuracy</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.subheader("📌 Features")

    st.write("✅ Employee Churn Prediction")
    st.write("✅ Interactive Dashboard")
    st.write("✅ Machine Learning Model")
    st.write("✅ HR Analytics")

# ---------------- DASHBOARD ----------------
elif page == "Dashboard":

    st.title("📈 HR Analytics Dashboard")

    fig1 = px.histogram(
        df,
        x="Salary",
        color="Churn",
        title="Salary Distribution"
    )

    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.scatter(
        df,
        x="Experience",
        y="Salary",
        color="Churn",
        title="Experience vs Salary"
    )

    st.plotly_chart(fig2, use_container_width=True)

    fig3 = px.pie(
        df,
        names="Churn",
        title="Employee Churn Distribution"
    )

    st.plotly_chart(fig3, use_container_width=True)

# ---------------- PREDICTION ----------------
elif page == "Prediction":

    st.title("🤖 Employee Prediction")

    st.write("Enter employee details below:")

    age = st.slider("Employee Age", 20, 60, 30)

    salary = st.slider(
        "Salary",
        25000,
        120000,
        50000
    )

    satisfaction = st.slider(
        "Job Satisfaction",
        0.0,
        1.0,
        0.5
    )

    overtime = st.selectbox(
        "Overtime",
        [0, 1]
    )

    experience = st.slider(
        "Years of Experience",
        1,
        20,
        5
    )

    if st.button("Predict Employee Churn"):

        input_df = pd.DataFrame({
            "Age": [age],
            "Salary": [salary],
            "Satisfaction": [satisfaction],
            "Overtime": [overtime],
            "Experience": [experience]
        })

        result = model.predict(input_df)[0]

        probability = model.predict_proba(input_df)[0][1]

        if result == 1:

            st.error(
                f"⚠️ Employee may leave the company.\n\nRisk Score: {round(probability*100,2)}%"
            )

        else:

            st.success(
                f"✅ Employee likely to stay.\n\nConfidence: {round((1-probability)*100,2)}%"
            )

# ---------------- ABOUT ----------------
elif page == "About":

    st.title("ℹ️ About Project")

    st.write(
        "This project uses Machine Learning to predict employee attrition."
    )

    st.subheader("🛠 Technologies Used")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Plotly")
    st.write("- Scikit-learn")

    st.subheader("🎯 Objective")

    st.write(
        "To help HR departments identify employees who are likely to leave the organization."
    )