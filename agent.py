import os, dotenv, momentum
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool

dotenv.load_dotenv()

@tool
def momentum_tool() -> str:
    """Returns current momentum signals for HDFC, ICICI and latest Bank-Nifty close."""
    sig = momentum.get_signals()
    return (f"HDFC momentum bullish: {sig['HDFC']}, "
            f"ICICI momentum bullish: {sig['ICICI']}, "
            f"Bank-Nifty close: {sig['BN_Close']}")

tools = [momentum_tool]
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful momentum-trading assistant."),
    ("user", "{input}"), MessagesPlaceholder(variable_name="agent_scratchpad")
])
agent = create_openai_tools_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

if __name__ == "__main__":
    while True:
        q = input("Ask: ")
        if q == "exit": break
        print(agent_executor.invoke({"input": q})["output"])