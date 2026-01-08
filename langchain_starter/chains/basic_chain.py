# chains/basic_chain.py
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from prompts.chat_prompt import chat_prompt

API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("GOOGLE_API_KEY / GEMINI_API_KEY not set")

_llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0.3,
    api_key=API_KEY,
)

_chain = chat_prompt | _llm | StrOutputParser()

def run_basic_chain(user_input: str) -> str:
    return _chain.invoke({"user_input": user_input})







'''from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

from prompts.chat_prompt import chat_prompt
from config.settings import OPENAI_API_KEY


def run_basic_chain(user_input: str) -> str:
    llm = ChatOpenAI(
        api_key=OPENAI_API_KEY,
        temperature=0.3,
    )

    chain = chat_prompt | llm | StrOutputParser()
    return chain.invoke({"user_input": user_input})'''

