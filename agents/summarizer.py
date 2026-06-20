from config import executor_llm


def summarize_text(text):

    prompt = f"""
Summarize the following content.

Content:
{text}
"""

    response = executor_llm.invoke(
        prompt
    )

    return response.content.strip()