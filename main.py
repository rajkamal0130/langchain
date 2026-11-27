from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("LANGSMITH_API_KEY")
tracing = os.getenv("LANGSMITH_TRACING")
openai_key = os.getenv("OPENAI_API_KEY")

print("LangSmith API Key Loaded:", bool(api_key))
print("LangSmith Tracing:", tracing)
print("Open AI API Key Loaded:", bool(openai_key))