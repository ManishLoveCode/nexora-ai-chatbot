from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-5.4-mini-2026-03-17')

messages = [
    SystemMessage(content='You are a helpul assistant'),
    HumanMessage(content='Tell me about langchain')
]

result = model.invoke(messages)

ai_messages = AIMessage(content=(result.content))
messages.append(ai_messages)

print(messages)