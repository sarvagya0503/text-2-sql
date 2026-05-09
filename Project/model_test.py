from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

model_name = "gaussalgo/T5-LM-Large-text2sql-spider"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

question = "Display names of employees"

schema = """
employees employee_id int, name text, salary int, department_id int [SEP]
departments department_id int, department_name text
"""

input_text = f"Question: {question} Schema: {schema}"

print("INPUT GOING TO MODEL:")
print(input_text)
print("-----END-----")

inputs = tokenizer(input_text, return_tensors="pt")

outputs = model.generate(
    **inputs,
    max_length=256
)

sql = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(sql)
