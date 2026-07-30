from typing import TypedDict
from langgraph.graph import StateGraph, START, END

#state definition for AI system
class AIState(TypedDict):
    question: str
    status: str
    answer: str


#receive question
def receive_question(state: AIState):
    print("\nNode 1: Receive Question")
    print("Current State:", state)

    state["status"] = "Question Received"

    print("Updated State:", state)
    return state


#process question
def process_question(state: AIState):
    print("\nNode 2: Process Question")
    print("Current State:", state)

    state["status"] = "Processing Question"

    print("Updated State:", state)
    return state


#generate answer
def generate_answer(state: AIState):
    print("\nNode 3: Generate Answer")
    print("Current State:", state)

    state["answer"] = (
        f"The answer to '{state['question']}' has been generated successfully."
    )
    state["status"] = "Completed"

    print("Updated State:", state)
    return state


#create the state graph
graph = StateGraph(AIState)

#add nodes
graph.add_node("receive_question", receive_question)
graph.add_node("process_question", process_question)
graph.add_node("generate_answer", generate_answer)

#add edges
graph.add_edge(START, "receive_question")
graph.add_edge("receive_question", "process_question")
graph.add_edge("process_question", "generate_answer")
graph.add_edge("generate_answer", END)

#graph compilation
app = graph.compile()

#initial state
initial_state = {
    "question": "What is LangGraph?",
    "status": "",
    "answer": ""
}

#run the graph 
final_state = app.invoke(initial_state)

print("\n=== Final State ===")
print(final_state)