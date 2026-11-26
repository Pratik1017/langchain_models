from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="microsoft/Phi-3.5-mini-instruct",
    task="text-generation"
    )

chatmodel = ChatHuggingFace(
    llm = llm
)

result = chatmodel.invoke("What is the capital of India?")

print(result.content)