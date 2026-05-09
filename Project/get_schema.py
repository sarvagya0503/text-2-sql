from sqlalchemy import create_engine, text

def prune_schema(schema_dict, relevant_tables):
    return {t: schema_dict[t] for t in relevant_tables if t in schema_dict}

def get_mysql_schema(conn_str):
    engine = create_engine(conn_str)

    query = """
    SELECT table_name, column_name, data_type
    FROM information_schema.columns
    WHERE table_schema = DATABASE();
    """

    schema_dict = {}

    with engine.connect() as conn:
        result = conn.execute(text(query))
        for table, column, dtype in result:
            dtype = normalize_type(dtype)
            schema_dict.setdefault(table, []).append(f"{column} {dtype}")

    return schema_dict

def get_postgres_schema(conn_str):
    engine = create_engine(conn_str)

    query = """
    SELECT table_name, column_name, data_type
    FROM information_schema.columns
    WHERE table_schema = 'public';
    """

    schema_dict = {}

    with engine.connect() as conn:
        result = conn.execute(text(query))
        for table, column, dtype in result:
            dtype = normalize_type(dtype)
            schema_dict.setdefault(table, []).append(f"{column} {dtype}")

    return schema_dict

def normalize_type(dtype):
    dtype = dtype.lower()

    if "int" in dtype:
        return "int"
    elif "char" in dtype or "text" in dtype:
        return "text"
    elif "float" in dtype or "double" in dtype or "decimal" in dtype:
        return "float"
    elif "date" in dtype or "time" in dtype:
        return "date"
    else:
        return "text"

def format_schema(schema_dict):
    formatted_tables = []

    for table, columns in schema_dict.items():
        col_string = ", ".join(columns)
        formatted_tables.append(f"{table} {col_string}")

    return " [SEP]\n".join(formatted_tables)


def get_formatted_schema(db_type, conn_str, relevant_tables=None):
    if db_type == "mysql":
        schema_dict = get_mysql_schema(conn_str)
    elif db_type == "postgres":
        schema_dict = get_postgres_schema(conn_str)
    else:
        raise ValueError("Unsupported DB")

    if relevant_tables:
        schema_dict = prune_schema(schema_dict, relevant_tables)

    return format_schema(schema_dict)
