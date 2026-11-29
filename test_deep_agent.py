
from deepagents import create_deep_agent
from langchain_ollama import ChatOllama
from langchain.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers and return the result."""
    return a * b

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0,
    num_predict=200,
    timeout=180
)

print("Creating Deep Agent...")

agent = create_deep_agent(
    model=llm,
    tools=[multiply],
    system_prompt=(
        "You are a helpful AI assistant. "
        "Use the multiply tool when multiplication is requested."
    )
)

print("Running agent...")

result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Use the multiply tool to calculate 25 multiplied by 16. Explain the result."
        }
    ]
})

print("\nFinal Answer:")
print(result["messages"][-1].content)