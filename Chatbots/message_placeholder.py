from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# chat template
chat_template = ChatPromptTemplate([
    ('system','You are a helpul customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

chat_history = []

# load_chat_history
with open('Chatbots/chat_history.txt') as f:
    chat_history.append(f.readline())

print(chat_history)

# create prompt
prompt = chat_template.invoke({
    'chat_history': chat_history, 'query': 'where is my refund'
})

print(prompt)