from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-120b", max_tokens=500)
response = llm.invoke("Say hello in one short sentence.")
print("REPLY:", response.content)
print("FULL:", response)