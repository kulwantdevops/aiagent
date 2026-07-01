import os
from google import genai
from google.genai import types

# 1. Initialize the client
# The SDK automatically picks up the GEMINI_API_KEY environment variable.
if "GEMINI_API_KEY" not in os.environ:
    raise ValueError("Please set your GEMINI_API_KEY environment variable.")

client = genai.Client()

# 2. Define Define tools (Python functions) your agent can use
def get_current_weather(location: str) -> str:
    """Get the current weather for a given location.

    Args:
        location: The city and state, e.g. San Francisco, CA or Tokyo, Japan.
    """
    # In a real application, you would call an actual weather API here.
    loc = location.lower()
    if "tokyo" in loc:
        return "The weather in Tokyo is 18°C and rainy."
    elif "paris" in loc:
        return "The weather in Paris is 22°C and sunny."
    else:
        return f"The weather in {location} is 20°C and partly cloudy."

# 3. Configure the Agent
# We use gemini-2.5-flash as the default for fast, agentic tasks.
MODEL_ID = 'gemini-2.5-flash'

config = types.GenerateContentConfig(
    system_instruction=(
        "You are a helpful AI assistant agent. You have access to tools to help answer "
        "questions. Always use your tools if a question requires specific or real-time data."
    ),
    # Providing the function directly to the tools list enables Function Calling
    tools=[get_current_weather],
    temperature=0.5,
)

# 4. Start an interactive chat session
def run_agent():
    print("AI Agent Initialized. Type 'quit' or 'exit' to stop.\n")
    
    # client.chats.create automatically manages conversation history
    chat = client.chats.create(model=MODEL_ID, config=config)
    
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ['quit', 'exit']:
                print("Goodbye!")
                break
                
            if not user_input.strip():
                continue

            # Send the message to the agent
            # The SDK automatically handles the multi-turn function calling execution under the hood
            response = chat.send_message(user_input)
            
            print(f"\nAgent: {response.text}\n")
            
        except Exception as e:
            print(f"\nAn error occurred: {e}\n")

if __name__ == "__main__":
    run_agent()