from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, AutoConfig
from get_schema import get_formatted_schema
from main_data import db_type,connection,setschema,setsql,VALIDATION_SET
from get_tables import print_data


def define_schema(db_type,conn_str):
    schema = get_formatted_schema(db_type,conn_str)
    return schema

def sql_generation(sql_prompt,schema):
    model_name = "gaussalgo/T5-LM-Large-text2sql-spider"

    config = AutoConfig.from_pretrained(model_name)
    config.tie_word_embeddings = False


    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    input_text = f"Question: {sql_prompt} Schema: {schema}"

    print("                       ")
    print("INPUT GOING TO MODEL:")
    print(input_text)
    print("-----END-----")
    print("                       ")

    inputs = tokenizer(input_text, return_tensors="pt")


    outputs = model.generate(
        **inputs,
        max_length=256
    )

    sql = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    return sql

def handle_sql(prompt_recieved):
    schema = define_schema(db_type,connection)
    print("Schema:", schema)
    print("                       ")
    setschema(schema)
    sql_generated = sql_generation(prompt_recieved,schema)
    print("SQL generated:",sql_generated)
    print("                       ")

    if(VALIDATION_SET.isdisjoint(sql_generated)):
        setsql(sql_generated)
        print_data(sql_generated)
    else:
        print("Changes to table not allowed!")
    
    return "---EXECUTION FINISHED---"




