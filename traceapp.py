
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv(override=True)

# Check whether the OpenAI key is available
print("OpenAI API Key Loaded:", bool(os.getenv("OPENAI_API_KEY")))

llm = ChatOpenAI(model="gpt-4o-mini")

prompts = [
    "What is Python?",
    "Explain LangChain in simple words.",
    "What is an LLM?"
]

for p in prompts:
    print(llm.invoke(p).content)

