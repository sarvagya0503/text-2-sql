from sqlalchemy import create_engine, text
from main_data import connection
from tabulate import tabulate
import pandas as pd

def load_table(table_name, connection_string,limit = 10000):
    engine = create_engine(connection_string)
    
    query = f"SELECT * FROM {table_name} LIMIT {limit}"
    df = pd.read_sql(query, engine)
    
    return df


def print_data(sql_generated):

    try:
        conn_str = connection
        engine = create_engine(conn_str)

        with engine.connect() as conn:
            result = conn.execute(text(sql_generated))
            
            columns = result.keys()      
            rows = result.fetchall()

            print(tabulate(rows, headers=columns, tablefmt="grid"))

    except:
        print("Generated SQL Query not valid")
