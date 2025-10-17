from foundry_local import FoundryLocalManager
from openai import OpenAI

model_alias = "phi-3.5-mini" # Choose any model available in your Foundry Local deployment

manager = FoundryLocalManager(model_alias)
endpoint = manager.endpoint
api_key = manager.api_key

client = OpenAI(
    api_key=api_key,
    base_url=endpoint,
)

model_info = manager.get_model_info(model_alias)
model_id = model_info.id if model_info else model_alias

conversation_history = []

def handle_message(
    user_message: str,
    full_doc_text: str,
):
    
    global conversation_history

    # Use full document text (ignore chunks)
    context_text = full_doc_text or ""

    cleaned_text = context_text.replace('\n', ' ')

    if len(conversation_history) == 0:
        system_prompt = f"""You are a helpful assistant answering questions about a document. Use ONLY the provided document content. If the answer is not present, say: 'Information not found in the provided document.' Do not invent details. Only respond in English (UK). <document>{cleaned_text}</document>"""
        conversation_history = [{"role": "system", "content": system_prompt}]

    conversation_history.append({"role": "user", "content": user_message})

    print("Messages to model:", conversation_history)

    response = client.chat.completions.create(
        model=model_id,
        messages=conversation_history,
        stream=False
    )
    assistant_text = response.choices[0].message.content

    # Store assistant
    conversation_history.append({
        "role": "assistant",
        "content": assistant_text, 
    })

    return assistant_text