import requests

OPENROUTER_API_KEY = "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"

# 🔥 FULL SCHEMA (YOUR DB)
SCHEMA = """
Table: employee_ml
Columns: emp_id int, gender enum, experience_years double, salary double, age double, performance_score double, projects_handled double, work_hours_per_week double, department varchar, education_level varchar, location varchar, attrition int

Table: sales_ml
Columns: date date, sales_amount double, units_sold double

Table: departments
Columns: dept_no char, dept_name varchar

Table: dept_emp
Columns: emp_no int, dept_no char, from_date date, to_date date

Table: dept_manager
Columns: emp_no int, dept_no char, from_date date, to_date date

Table: salaries
Columns: emp_no int, salary int, from_date date, to_date date

Table: titles
Columns: emp_no int, title varchar, from_date date, to_date date
"""


def preprocess_prompt(prompt):
    prompt = prompt.lower()

    # 🔥 SMART MAPPING (BASED ON YOUR REAL SCHEMA)
    prompt = prompt.replace("employee id", "emp_id")
    prompt = prompt.replace("id", "emp_id")
    prompt = prompt.replace("age", "age")
    prompt = prompt.replace("experience", "experience_years")
    prompt = prompt.replace("performance", "performance_score")
    prompt = prompt.replace("projects", "projects_handled")

    return prompt


def generate_sql(prompt):

    prompt = preprocess_prompt(prompt)

    full_prompt = f"""
You are a STRICT MySQL query generator.

Database Schema:
{SCHEMA}

STRICT RULES:
- ONLY SELECT queries
- MUST include WHERE if condition is given
- NEVER ignore conditions
- NEVER use LIMIT unless user asks
- Use EXACT column names from schema
- Use correct table (employee_ml for employee queries, sales_ml for sales)

Examples:

User: employees with age > 35
SQL: SELECT * FROM employee_ml WHERE age > 35;

User: employees with salary > 50000
SQL: SELECT * FROM employee_ml WHERE salary > 50000;

User: sales for last 10 days
SQL: SELECT * FROM sales_ml ORDER BY date DESC LIMIT 10;

User Query:
{prompt}

SQL:
"""

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "nvidia/nemotron-3-super-120b-a12b:free",
            "temperature": 0,
            "messages": [{"role": "user", "content": full_prompt}]
        }
    )

    try:
        output = response.json()
        sql = output["choices"][0]["message"]["content"]

        return sql.strip().replace("```sql", "").replace("```", "")

    except:
        return "SELECT * FROM employee_ml;"