from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFacePipeline(
    # model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_token = 100
    )
)

chatmodel = ChatHuggingFace(llm=llm)


result = chatmodel.invoke("What is the capital of India?")

print(result.content)