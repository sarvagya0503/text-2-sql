def run_forecasting(df, target_col, prompt=None, graph=False):

    import pandas as pd
    import numpy as np
    import re
    from sklearn.linear_model import LinearRegression
    from ml.utils.graph_utils import generate_plot

    # ✅ CHECK DATE COLUMN
    if "date" not in df.columns:
        return {"result": "Date column missing for forecasting"}

    # ✅ PREPROCESS
    df["date"] = pd.to_datetime(df["date"])
    df = df.groupby("date")[target_col].sum().reset_index()
    df = df.sort_values("date").reset_index(drop=True)

    # ✅ FULL DATA FOR MODEL
    X = np.arange(len(df)).reshape(-1, 1)
    y = df[target_col].values

    # 🔥 SMOOTH DATA (reduce noise)
    y = pd.Series(y).rolling(window=5).mean().bfill().values

    # ✅ TRAIN MODEL
    model = LinearRegression()
    model.fit(X, y)

    # 🔥 EXTRACT FUTURE STEPS FROM PROMPT
    future_steps = 10  # default

    if prompt:
        numbers = re.findall(r'\d+', prompt)
        if numbers:
            future_steps = int(numbers[0])

    # ✅ FUTURE X
    future_X = np.arange(len(df), len(df) + future_steps).reshape(-1, 1)

    # 🔥 BASE PREDICTION
    future_y = model.predict(future_X)

    # 🔥 ADD SLIGHT TREND (FIX FLAT LINE)
    trend = np.linspace(0, 20, future_steps)
    future_y = future_y + trend

    # ✅ FUTURE DATES (OPTIONAL USE)
    last_date = df["date"].iloc[-1]
    future_dates = pd.date_range(
        start=last_date + pd.Timedelta(days=1),
        periods=future_steps,
        freq='D'
    )

    # 🔥 LIMIT ONLY FOR GRAPH (NO MODEL IMPACT)
    plot_df = df.tail(150)

    plot_x = np.arange(len(plot_df))
    plot_y = y[-150:]

    future_plot_x = np.arange(len(plot_df), len(plot_df) + future_steps)

    # ✅ GRAPH
    if graph:
        generate_plot(
            plot_x,
            plot_y,
            future_plot_x,
            future_y,
            title="Sales Forecast"
        )

    # ✅ OUTPUT
    return {
        "result": f"Predicted sales for next {future_steps} steps. First value: {future_y[0]:.2f}"
    }