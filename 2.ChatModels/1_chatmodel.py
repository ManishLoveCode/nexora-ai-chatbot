from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-6.1-terra", temperature=0, max_completion_tokens=100)

result = model.invoke("What is the capital of India")
print(result)