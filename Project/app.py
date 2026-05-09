import streamlit as st
from router import route_prompt

# 🔥 PAGE CONFIG
st.set_page_config(
    page_title="AI ML System",
    page_icon="🤖",
    layout="wide"
)

# 🎨 HEADER
st.markdown("""
    <h1 style='text-align: center; color: #4CAF50;'>
    🤖 AI Powered ML + Text-to-SQL System
    </h1>
    <p style='text-align: center;'>
    Regression • Classification • Forecasting • Analysis • Text-to-SQL
    </p>
""", unsafe_allow_html=True)

st.markdown("---")

# 🔥 MODE SELECTOR
mode = st.sidebar.selectbox(
    "⚙️ Choose Mode",
    ["ML Analytics", "Text to SQL"]
)

# 🔥 SIDEBAR EXAMPLES
st.sidebar.title("📌 Try These Examples")

if mode == "ML Analytics":

    st.sidebar.markdown("### 🔮 Forecasting")
    st.sidebar.write("- forecast sales for next 10 days")
    st.sidebar.write("- predict future sales trend")

    st.sidebar.markdown("### 📊 Analysis")
    st.sidebar.write("- analyze salary vs experience")
    st.sidebar.write("- show age vs salary graph")

    st.sidebar.markdown("### 🧠 Classification")
    st.sidebar.write("- will employee leave")
    st.sidebar.write("- will employee leave with low salary")

    st.sidebar.markdown("### 💰 Regression")
    st.sidebar.write("- predict salary for 5 years experience")

else:
    st.sidebar.markdown("### 🧾 Text to SQL")
    st.sidebar.write("- show all employees")
    st.sidebar.write("- employees with salary > 50000")
    st.sidebar.write("- average salary by department")

st.sidebar.markdown("---")
st.sidebar.info("💡 Tip: Use natural language")

# 🎯 INPUT
st.subheader("💬 Enter Your Query")

col1, col2 = st.columns([4, 1])

with col1:
    prompt = st.text_input(
        "Enter your query here...",
        placeholder="e.g. predict salary for 5 years experience"
    )

with col2:
    run_btn = st.button("🚀 Run")

st.markdown("---")

# 🚀 OUTPUT
if run_btn:

    if prompt.strip() == "":
        st.warning("⚠️ Please enter a query")

    else:
        with st.spinner("Processing... 🤖"):

            result = route_prompt(
                prompt,
                mode="sql" if mode == "Text to SQL" else "ml"
            )

        st.markdown("## ✅ Result")

        # =========================
        # 🔹 TEXT → SQL OUTPUT
        # =========================
        if mode == "Text to SQL":

            if isinstance(result, dict):

                # 🔥 SQL QUERY
                if "sql" in result:
                    st.markdown("### 🧾 Generated SQL Query")
                    st.code(result["sql"], language="sql")

                # 🔥 SQL RESULT
                if "data" in result:

                    data = result["data"]

                    if isinstance(data, str):
                        st.error(f"❌ SQL Error: {data}")

                    elif data is None or (hasattr(data, "empty") and data.empty):
                        st.warning("⚠️ No data found")

                    else:
                        st.markdown("### 📊 Query Result")
                        st.dataframe(data, use_container_width=True)

                        # 🚀 AUTO CHART (NEW 🔥)
                        st.markdown("### 📈 Auto Visualization")

                        try:
                            numeric_cols = data.select_dtypes(include=["int64", "float64"]).columns

                            if len(numeric_cols) >= 1:
                                st.line_chart(data[numeric_cols])
                            else:
                                st.info("No numeric columns for chart")

                        except:
                            st.info("Chart not available")

                        # 🚀 DOWNLOAD BUTTON (NEW 🔥)
                        csv = data.to_csv(index=False).encode("utf-8")
                        st.download_button(
                            "📥 Download CSV",
                            csv,
                            "query_result.csv",
                            "text/csv"
                        )

            else:
                st.error("❌ Failed to process request")

        # =========================
        # 🔹 ML OUTPUT
        # =========================
        else:

            if isinstance(result, dict):

                # 🔥 MAIN RESULT
                if "result" in result:
                    if "leave" in result["result"].lower():
                        st.error(result["result"])
                    else:
                        st.success(result["result"])

                # 🔥 PROBABILITY
                col1, col2 = st.columns(2)

                if "leave_probability" in result:
                    col1.metric("Leave Probability", result["leave_probability"])

                if "stay_probability" in result:
                    col2.metric("Stay Probability", result["stay_probability"])

                # 🔥 TABLE
                if "data" in result:
                    st.markdown("### 📊 Data Preview")
                    st.dataframe(result["data"], use_container_width=True)

                # 🔥 GRAPH
                if "graph" in result:
                    st.markdown("### 📈 Visualization")
                    st.pyplot(result["graph"])

            else:
                st.success(result)

st.markdown("---")

# 🎨 FOOTER
st.markdown("""
    <div style='text-align: center; color: grey;'>
    Developed by Siddharth, Sarvagya, Priyash, Varun, Vraj
    </div>
""", unsafe_allow_html=True)