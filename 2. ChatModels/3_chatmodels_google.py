from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

chatmodel = ChatGoogleGenerativeAI(model="gpt-4o-mini")

result = chatmodel.invoke("What is the capital of India?")

print(result.content)