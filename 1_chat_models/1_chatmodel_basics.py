from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load env varibles form .env
load_dotenv()

# create a chatOpenAI model
model = ChatGroq(model="qwen/qwen3.6-27b")

# Invoke the model with message
result = model.invoke("What is 81 divided by 9")
print("Full result:", result)
print("Content only:", result.content)