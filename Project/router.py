import pandas as pd
from sqlalchemy import create_engine

from ml.models.text2sql import generate_sql
from ml.models.regression import run_regression
from ml.models.classification import run_classification
from ml.models.forecasting import run_forecasting
from ml.models.analysis import run_analysis

DB_URI = "mysql+pymysql://root:1234@localhost/employees"
engine = create_engine(DB_URI)


def load_data(table_name):
    return pd.read_sql(f"SELECT * FROM {table_name}", engine)


def execute_sql(query):
    try:
        if not query.lower().strip().startswith("select"):
            return "Only SELECT queries allowed"

        return pd.read_sql(query, engine)

    except Exception as e:
        return str(e)


def route_prompt(prompt, mode="ml"):

    prompt = prompt.lower()

    # 🔹 TEXT → SQL
    if mode == "sql":

        sql_query = generate_sql(prompt)
        result = execute_sql(sql_query)

        return {
            "sql": sql_query,
            "data": result
        }

    # 🔹 ML MODE
    table = "sales_ml" if "sales" in prompt else "employee_ml"
    df = load_data(table)

    if "predict" in prompt and "salary" in prompt:
        return run_regression(df, "salary", prompt)

    elif "leave" in prompt or "attrition" in prompt:
        return run_classification(df, "attrition", prompt)

    elif "forecast" in prompt or "future" in prompt:
        return run_forecasting(df, "sales_amount", prompt, graph=True)

    elif "analyze" in prompt or "trend" in prompt:
        return run_analysis(df, prompt, graph=True)

    return {"result": "Could not understand prompt"}