from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
from langchain_core.messages import AnyMessage
import operator, rag, momentum

class State(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    momentum_data: dict
    news_summary: str
    final_call: str

def fetch_momentum(state: State):
    return {"momentum_data": momentum.get_signals()}

def fetch_news(state: State):
    # placeholder – could use GoogleNews or any API
    return {"news_summary": "No major bank news today."}

def combine(state: State):
    m = state["momentum_data"]
    news = state["news_summary"]
    hdfc = "bullish" if m["HDFC"] else "bearish"
    icici = "bullish" if m["ICICI"] else "bearish"
    call = f"HDFC {hdfc}, ICICI {icici}. News: {news}. Overall: likely up" if m["HDFC"] and m["ICICI"] else "mixed/neutral"
    return {"final_call": call}

workflow = StateGraph(State)
workflow.add_node("fetch_momentum", fetch_momentum)
workflow.add_node("fetch_news", fetch_news)
workflow.add_node("combine", combine)
workflow.set_entry_point("fetch_momentum")
workflow.add_edge("fetch_momentum", "fetch_news")
workflow.add_edge("fetch_news", "combine")
workflow.add_edge("combine", END)
app = workflow.compile()

if __name__ == "__main__":
    result = app.invoke({"messages": [], "momentum_data": {}, "news_summary": "", "final_call": ""})
    print(result["final_call"])