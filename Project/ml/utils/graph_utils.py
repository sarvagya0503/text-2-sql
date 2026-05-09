import matplotlib.pyplot as plt
import streamlit as st

def generate_plot(x, y, fx=None, fy=None, title="Graph"):

    import matplotlib.pyplot as plt
    import streamlit as st

    fig, ax = plt.subplots()

    # 🔵 Actual
    ax.plot(x, y, color='blue', linewidth=2, alpha=0.7, label="Actual")

    # 🔴 Forecast (DOTTED + CLEAN)
    if fx is not None and fy is not None:
        ax.plot(
            fx,
            fy,
            linestyle=':',
            marker='o',
            color='red',
            linewidth=3,
            label="Forecast"
        )

    # ⚫ Now line
    ax.axvline(x=x[-1], linestyle='--', color='black', label="Now")

    ax.set_title(title)
    ax.set_xlabel("Time Step")
    ax.set_ylabel("Value")

    ax.legend()
    ax.grid(True)

    st.pyplot(fig)