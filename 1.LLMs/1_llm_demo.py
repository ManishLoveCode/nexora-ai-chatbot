from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model='gpt-6.1-terra')

result = llm.invoke("what is the capital of India")

print(result)