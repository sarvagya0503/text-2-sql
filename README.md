🤖 AI-Powered ML + Text-to-SQL System
📌 Overview
This project is an intelligent system that allows users to interact with data using natural language queries. It integrates Text-to-SQL and Machine Learning models into a single platform, enabling users to perform data retrieval, prediction, forecasting, and analysis without technical expertise.

🚀 Features
💬 Natural Language Query Interface

🧾 Text-to-SQL Conversion (via OpenRouter API)

📊 Data Analysis & Visualization

🔮 Sales Forecasting

🧠 Classification (Employee Attrition Prediction)

💰 Regression (Salary Prediction)

⚡ Real-time Results with Interactive UI

🧠 Technologies Used
Frontend: Streamlit

Backend: Python

Database: MySQL

Libraries: Pandas, NumPy, Scikit-learn, Matplotlib

API: OpenRouter (LLM for Text-to-SQL)

ORM: SQLAlchemy

🏗️ Project Structure
project/
│
├── app.py                # Streamlit UI
├── router.py             # Query routing logic
├── get_schema.py         # Schema extraction (optional)
│
├── ml/
│   └── models/
│       ├── regression.py
│       ├── classification.py
│       ├── forecasting.py
│       ├── analysis.py
│       └── text2sql.py
│
└── database/
⚙️ How It Works
User enters a query in natural language

Router identifies the intent:

SQL query → Text-to-SQL module

ML task → Appropriate ML model

System processes the request

Output is displayed as:

Tables

Predictions

Graphs

🧪 Example Queries
🔹 Text-to-SQL
show all employees

employees with salary > 50000

🔹 ML Analytics
predict salary for 5 years experience

will employee leave with low salary

forecast sales for next 10 days

analyze salary vs age

🛠️ Setup Instructions
Clone the repository

git clone <repo-link>
cd project
Install dependencies

pip install -r requirements.txt
Setup MySQL database

Create database: employees

Import required tables

Add your OpenRouter API key in:

ml/models/text2sql.py
Run the app

streamlit run app.py
💡 Use Cases
HR Analytics (Attrition Prediction)

Business Intelligence

Sales Forecasting

Data Analysis for Non-Technical Users

🧾 Conclusion
This project simplifies data interaction by combining AI, SQL, and ML into a single system. It enables users to extract insights, make predictions, and analyze data using simple natural language, making it highly efficient and user-friendly.
