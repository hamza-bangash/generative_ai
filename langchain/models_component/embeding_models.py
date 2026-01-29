from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

text='Hello world'

embeding = OpenAIEmbeddings(model='text-embedding-3-small', dimensions=50)

vector = embeding.embed_query(text)