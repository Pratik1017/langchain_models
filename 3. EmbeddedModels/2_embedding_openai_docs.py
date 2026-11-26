from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model="Qwen/Qwen3-Embedding-0.6B", dimensions=32)

documents = [
    "What is the capital of india?",
    "What is the capital of india?",
    "What is the capital of india?"
]

result = embedding.embed_documents(documents)

print(str(result))