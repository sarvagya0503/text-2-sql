
schema_copy = ""
sql_copy = ""
connection = "mysql+pymysql://root:1234@localhost:3306/employees"
db_type = "mysql"
tokens = {}

VALIDATION_SET= {"alter","modify","rename","delete"}

def setprompt(user_prompt):
    global prompt
    prompt = user_prompt

def setschema(table_schema):
    global schema_copy
    schema_copy = table_schema

def setsql(sql_gen):
    global sql_copy
    sql_copy = sql_gen

def settokens(prompt_tokens):
    global tokens
    tokens = prompt_tokens