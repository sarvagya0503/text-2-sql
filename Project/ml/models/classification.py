def run_classification(df, target_col, prompt=None):

    import pandas as pd
    from sklearn.tree import DecisionTreeClassifier

    # ✅ STEP 1: CLEAN TARGET COLUMN
    df[target_col] = df[target_col].astype(str).str.strip().str.lower()

    df[target_col] = df[target_col].replace({
        "yes": 1, "y": 1, "1": 1,
        "no": 0, "n": 0, "0": 0
    })

    df[target_col] = pd.to_numeric(df[target_col], errors='coerce')

    # remove invalid rows
    df = df.dropna(subset=[target_col])

    if len(df) == 0:
        return {"result": "No valid data found"}

    # fill missing values safely
    df = df.fillna(df.mean(numeric_only=True))

    # ✅ FEATURES
    X = df.drop(columns=[target_col])
    y = df[target_col]

    X = pd.get_dummies(X)

    # ✅ MODEL (balanced to avoid bias)
    model = DecisionTreeClassifier(max_depth=4, class_weight='balanced', random_state=42)
    model.fit(X, y)

    # 🔥 IMPORTANT FIX → RANDOM BASE INPUT
    input_data = X.sample(1).copy()

    # 🔥 MODIFY INPUT BASED ON PROMPT (STRONG EFFECT)
    if prompt:
        prompt = prompt.lower()

        if "low salary" in prompt and "salary" in df.columns:
            input_data["salary"] = df["salary"].min()

        if "high salary" in prompt and "salary" in df.columns:
            input_data["salary"] = df["salary"].max()

        if "low performance" in prompt and "performance_score" in df.columns:
            input_data["performance_score"] = df["performance_score"].min()

        if "high performance" in prompt and "performance_score" in df.columns:
            input_data["performance_score"] = df["performance_score"].max()

        if "less experience" in prompt and "experience_years" in df.columns:
            input_data["experience_years"] = df["experience_years"].min()

        if "more experience" in prompt and "experience_years" in df.columns:
            input_data["experience_years"] = df["experience_years"].max()

    # ✅ PREDICTION
    pred = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0]

    leave_prob = prob[1] * 100
    stay_prob = prob[0] * 100

    # ✅ FINAL RESULT
    if pred == 1:
        result = f"Employee will leave (Confidence: {leave_prob:.2f}%)"
    else:
        result = f"Employee will stay (Confidence: {stay_prob:.2f}%)"

    return {
        "result": result,
        "leave_probability": f"{leave_prob:.2f}%",
        "stay_probability": f"{stay_prob:.2f}%"
    }