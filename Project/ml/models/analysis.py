def run_analysis(df, prompt=None, graph=False):

    import matplotlib.pyplot as plt
    import streamlit as st
    import pandas as pd
    import numpy as np

    prompt = prompt.lower()
    result = ""

    # 🔥 SELECT FEATURE BASED ON PROMPT
    if "salary" in prompt and "experience" in prompt:
        x_col = "experience_years"
        y_col = "salary"
        title = "Salary vs Experience"

    elif "age" in prompt:
        x_col = "age"
        y_col = "salary"
        title = "Salary vs Age"

    elif "performance" in prompt:
        x_col = "performance_score"
        y_col = "salary"
        title = "Performance vs Salary"

    elif "projects" in prompt:
        x_col = "projects_handled"
        y_col = "salary"
        title = "Projects vs Salary"

    else:
        # default
        x_col = "experience_years"
        y_col = "salary"
        title = "Default Salary Analysis"

    # ✅ CLEAN DATA
    df[x_col] = pd.to_numeric(df[x_col], errors="coerce")
    df[y_col] = pd.to_numeric(df[y_col], errors="coerce")
    df = df.dropna(subset=[x_col, y_col])

    # 🔥 SAMPLE DATA (FIXES DENSE BLOCK ISSUE)
    sample_df = df.sample(n=min(200, len(df)), random_state=42)

    x = sample_df[x_col].values
    y = sample_df[y_col].values

    # ✅ RESULT TEXT
    result = f"Showing analysis of {y_col} vs {x_col}"

    # 🔥 GRAPH
    if graph:
        fig, ax = plt.subplots()

        # scatter
        ax.scatter(x, y, alpha=0.5, s=20, color="blue")

        # 🔥 ADD TREND LINE (VERY IMPORTANT)
        z = np.polyfit(x, y, 1)
        p = np.poly1d(z)

        x_sorted = np.sort(x)
        ax.plot(x_sorted, p(x_sorted), color='red', linewidth=2)

        ax.set_title(title)
        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col)

        ax.grid(True)
        st.pyplot(fig)

    return {"result": result}