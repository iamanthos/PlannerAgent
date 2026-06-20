from tools.calculator import calculator
from tools.search import web_search
from tools.file_reader import read_file

from agents.summarizer import (
    summarize_text
)


def executor_node(state):

    plan = state["plan"]

    print("\n===== EXECUTION PLAN =====")
    print(plan)

    steps = plan.get(
        "steps",
        []
    )

    context = {}

    final_result = ""

    for step in steps:

        tool = step.get(
            "tool"
        )

        print(
            f"\nExecuting: {tool}"
        )

        # ===================
        # Calculator
        # ===================

        if tool == "calculator":

            expression = step.get(
                "input",
                ""
            )

            result = calculator(
                expression
            )

            context[
                "calculator_result"
            ] = result

            final_result = str(
                result
            )

        # ===================
        # Web Search
        # ===================

        elif tool == "web_search":

            query = step.get(
                "input",
                ""
            )

            result = web_search(
                query
            )

            context[
                "search_results"
            ] = result

            print(
                "\nStored search results"
            )

        # ===================
        # File Reader
        # ===================

        elif tool == "file_reader":

            content = read_file(
                "data/sample.txt"
            )

            context[
                "document"
            ] = content

            print(
                "\nStored document"
            )

        # ===================
        # Summarize
        # ===================

        elif tool == "summarize":

            text = ""

            if "search_results" in context:

                text = str(
                    context[
                        "search_results"
                    ]
                )

            elif "document" in context:

                text = context[
                    "document"
                ]

            summary = summarize_text(
                text
            )

            context[
                "summary"
            ] = summary

            final_result = summary

    return {
        "answer": final_result
    }