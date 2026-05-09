def detect_target_column(prompt, df):
    prompt = prompt.lower()

    if "salary" in prompt:
        return "salary"
    elif "attrition" in prompt or "leave" in prompt:
        return "attrition"
    elif "performance" in prompt:
        return "performance_score"
    elif "experience" in prompt:
        return "experience_years"
    elif "projects" in prompt:
        return "projects_handled"
    elif "work hours" in prompt:
        return "work_hours_per_week"

    # fallback → last numeric column
    numeric_df = df.select_dtypes(include=["number"])
    return numeric_df.columns[-1]