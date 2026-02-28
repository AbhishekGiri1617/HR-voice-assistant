from llm import llm
import json

def evaluate_candidate(conversation_history):
    prompt = f"""
    Based on this conversation:
    {conversation_history}

    Extract structured candidate information and evaluate.
    Return JSON only.
    """

    response = llm.invoke(prompt)
    return json.loads(response.content)