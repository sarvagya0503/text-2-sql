from ml.intent_detector import detect_ml_task
from ml.models.forecasting import run_forecasting
from ml.models.regression import run_regression
from ml.models.classification import run_classification
from ml.models.analysis import run_analysis
from ml.utils.column_detector import detect_target_column
from ml.intent_detector import detect_ml_task


def ml_pipeline(prompt, df):

    task = detect_ml_task(prompt)
    print("Detected task:", task)
    target_col = detect_target_column(prompt, df)

    if task == "forecast":
        return run_forecasting(df, target_col, graph=True)

    elif task == "classification":
        return run_classification(df, target_col, prompt)

    elif task == "regression":
        return run_regression(df, target_col, prompt)

    elif task == "analysis":
        return run_analysis(df, target_col, graph=True)

    else:
        return {"result": "Task not supported"}