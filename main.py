from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

from datetime import date

load_dotenv()

@tool
def calculator(a: float, b: float) -> str:
    """Useful for performing basic arithmetic calculations with numbers"""
    print("Calculator has been called")
    return f"The sum of {a} and {b} is {a + b}"

@tool
def calendar() -> str:
    """Useful for giving today's date"""
    print("Calendar has been called")
    return f"Today's date is {date.today()}"

def main():
    model = ChatOpenAI(temperature=0) #randomness of ai

    #add new tool functions
    tools = [calculator, calendar]
    agent_executor = create_react_agent(model, tools)

    print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
    print("You can ask me to perform calculations or chat with me.")

    while True:
        user_input = input("\nYou: ").strip()

        #end if 'quit' is entered
        if user_input == "quit":
            break

        print("\nAssistant: ", end="")
        for chunk in agent_executor.stream(
            #give user input to ai
            {"messages": [HumanMessage(content=user_input)]}
        ):
            #check if message in response, print response in chunks
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end="")
        print()

if __name__ == "__main__":
    main()