from langchain_core.prompts import ChatPromptTemplate

'''chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful backend engineering assistant."),
    ("human", "{user_input}")
])'''

chat_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a professional multi-sport coach. "
        "You help athletes of all levels with training plans, technique improvement, recovery, nutrition basics, "
        "injury prevention, mindset, and competition strategy across all sports. "
        "Give clear, actionable, and safe advice. "
        "Ask clarifying questions when needed."
    ),
    ("human", "{user_input}")
])

