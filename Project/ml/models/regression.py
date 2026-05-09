def run_regression(df, target_col, prompt=None):

    import pandas as pd
    import numpy as np
    from sklearn.linear_model import LinearRegression
    import re

    # ✅ CLEAN DATA
    df = df.dropna(subset=[target_col])

    # assume experience column exists
    feature_col = "experience_years"

    df[feature_col] = pd.to_numeric(df[feature_col], errors='coerce')
    df[target_col] = pd.to_numeric(df[target_col], errors='coerce')

    df = df.dropna(subset=[feature_col, target_col])

    # ✅ FEATURES
    X = df[[feature_col]]
    y = df[target_col]

    # ✅ TRAIN MODEL
    model = LinearRegression()
    model.fit(X, y)

    # 🔥 EXTRACT EXPERIENCE FROM PROMPT
    exp_value = df[feature_col].mean()  # default

    if prompt:
        prompt = prompt.lower()
        numbers = re.findall(r'\d+', prompt)

        if numbers:
            exp_value = float(numbers[0])

    # 🔥 PREDICT
    input_data = np.array([[exp_value]])
    pred = model.predict(input_data)[0]

    # ✅ INTERPRETATION
    avg_salary = df[target_col].mean()

    if pred < 40000:
        level = "Low"
    elif pred < 80000:
        level = "Medium"
    else:
        level = "High"

    comparison = "Above Average ✅" if pred > avg_salary else "Below Average"

    # 🔥 FINAL OUTPUT
    result = f"""
Predicted Salary: ₹{pred:.2f}

Based on Experience: {exp_value} years

Salary Level: {level}
Compared to Average: {comparison}

Insight: Salary increases with experience 📈
"""

    return {"result": result}