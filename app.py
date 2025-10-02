import streamlit as st, graph, agent
st.title("LLM-powered Dual-Momentum Bank-Nifty Predictor")
q = st.text_input("Ask anything (or leave empty for today’s prediction)")
if st.button("Run"):
    if q:
        ans = agent.agent_executor.invoke({"input": q})["output"]
        st.write(ans)
    else:
        res = graph.app.invoke({"messages": [], "momentum_data": {}, "news_summary": "", "final_call": ""})
        st.write("Graph workflow result:", res["final_call"])