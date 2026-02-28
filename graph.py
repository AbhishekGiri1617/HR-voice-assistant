from langgraph.graph import StateGraph, END
from state import HRState
from llm import llm, SYSTEM_PROMPT

def conversation_node(state: HRState):
    response = llm.invoke(
        [{"role": "system", "content": SYSTEM_PROMPT}] + state["messages"]
    )
    state["messages"].append({"role": "assistant", "content": response.content})
    return state

workflow = StateGraph(HRState)
workflow.add_node("conversation", conversation_node)
workflow.set_entry_point("conversation")
workflow.add_edge("conversation", END)

app = workflow.compile()