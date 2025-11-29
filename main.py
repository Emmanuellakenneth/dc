from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_groq import ChatGroq

load_dotenv()

# Example: using Groq through LangChain
llm = ChatGroq(model="llama3-8b-8192", temperature=0.7)

response = llm.invoke("Write a poem about a lonely computer")
print(response.content)
