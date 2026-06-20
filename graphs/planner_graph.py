from langgraph.graph import (
    StateGraph,
    END
)

from state.agent_state import (
    AgentState
)

from agents.planner import (
    planner_node
)

from agents.executor import (
    executor_node
)


builder = StateGraph(
    AgentState
)

builder.add_node(
    "planner",
    planner_node
)

builder.add_node(
    "executor",
    executor_node
)

builder.set_entry_point(
    "planner"
)

builder.add_edge(
    "planner",
    "executor"
)

builder.add_edge(
    "executor",
    END
)

graph = builder.compile()