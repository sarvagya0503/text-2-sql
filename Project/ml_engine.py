from ml.ml_router import ml_pipeline
from get_tables import load_table   # function to load full table
from main_data import connection


# 🔹 Step 1: Detect which table to use
def detect_table(prompt):
    prompt = prompt.lower()

    # 🔥 employee-related tasks
    if any(word in prompt for word in ["salary", "employee", "attrition", "performance", "experience", "projects", "work"]):
        return "employee_ml"
    
    elif "forecast" in prompt:
        return "sales_ml"   # not employee_ml
    
    # 🔥 future: sales
    elif "sales" in prompt:
        return "sales_ml"

    return None

# 🔹 Step 2: Main ML Handler
def handle_ml(prompt):
    
    print("\n--- ML ENGINE STARTED ---")

    # Step 2.1: Detect table
    table_name = detect_table(prompt)

    if not table_name:
        return "❌ Could not detect relevant table"

    print(f"Using table: {table_name}")

    # Step 2.2: Load full table data
    try:
        df = load_table(table_name, connection)
    except Exception as e:
        return f"❌ Error loading data: {str(e)}"

    print("Data loaded successfully")
    print(df.head())

    # Step 2.3: Run ML pipeline
    result = ml_pipeline(prompt, df)

    print("--- ML ENGINE FINISHED ---\n")

    return result