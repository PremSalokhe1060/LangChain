# System message : It means the broad context to conversation, ex. Hey, you are professional python software engg help me to write this code 

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq

# load the environment variables from .env file
load_dotenv()

# Create model
model = ChatGroq(model="qwen/qwen3.6-27b")

messags = [
    SystemMessage(content="Solve the following math problem"),
    HumanMessage(content="What is 81 divided by 9?")
]

# Invoke model
result = model.invoke(messags)
print(f"Answer from AI:", {result.content})

