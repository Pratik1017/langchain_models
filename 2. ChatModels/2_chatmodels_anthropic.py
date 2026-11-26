from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

chatmodel = ChatAnthropic(model="claude-haiku-5-5" , temperature=0)

result = chatmodel.invoke("capital of india?")

print(result.content)