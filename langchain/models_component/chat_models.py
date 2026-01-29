from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4.1-mini')

results = model.invoke('What is the meaning of name Hamza')

print(results.content)