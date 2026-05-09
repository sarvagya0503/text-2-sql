ML_TASKS = {
    "forecast": ["predict", "forecast", "next", "future"],
    "classification": ["attrition", "churn", "leave"],
    "regression": ["salary", "price", "estimate"],
    "analysis": ["growth", "trend", "increase", "rate"]
}


def detect_ml_task(prompt):
    prompt = prompt.lower()

    if "forecast" in prompt or "future" in prompt:
        return "forecast"

    elif "trend" in prompt or "growth" in prompt:
        return "analysis"

    elif "leave" in prompt or "attrition" in prompt:
        return "classification"

    elif "predict" in prompt or "estimate" in prompt:
        return "regression"

    return "regression"