from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model="Qwen/Qwen3-Embedding-0.6B", dimensions=32)

result = embedding.aembed_query("What is the capital of india?")

print(str(result))