# LangGraph(AI Question workflow)

## About:
This project was created to understand the basics of LangGraph. The goal was to learn how a workflow is built using nodes, edges, and a shared state.
For this project, I created a simple AI Question Workflow with three nodes. Each node performs a specific task and passes the updated state to the next node. The state is printed after every step to show how data moves through the workflow.

## Workflow
The workflow is:

1.Receive Question
2.Process Question
3.Generate Answer

START --> receives question --> process question --> generates answer --> END

## Concepts Covered
- LangGraph
- Nodes
- Edges
- State
- StateGraph

## Project Structure
```
LangGraph-Intro/
│── main.py
│── requirements.txt
│── README.md
│── .gitignore
```
## How to Run

1. Clone the repository.
2. Create and activate a virtual environment.

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the required packages.

```bash
pip install -r requirements.txt
```

4. Run the project.

```bash
python main.py
```

## Output
The program prints the state at each node so it's easy to see how the information changes as it moves through the workflow. At the end, it displays the final state.
