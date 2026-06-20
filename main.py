from graphs.planner_graph import graph


query = input(
    "Enter your question: "
)

result = graph.invoke(
    {
        "query": query
    }
)

print("\nANSWER:\n")
print(
    result["answer"]
)