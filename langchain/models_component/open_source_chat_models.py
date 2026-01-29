from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="mistralai/Mistral-7B-Instruct-v0.2",
    task="text-generation",
    max_new_tokens=200,
    temperature=0.2
)

chat = ChatHuggingFace(llm=llm)

result = chat.invoke("What is the difference between an LLM model and a chat model?")
print(result.content)
