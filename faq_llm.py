import json
from typing import List, Dict
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os 

load_dotenv()

APP_NAME = "PopTalk"
FAQ_FILE = "popTalk_faq.json"

# Load FAQs
def load_faqs(path: str = FAQ_FILE) -> List[Dict[str, str]]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)

FAQ_PROMPT = PromptTemplate(
    input_variables=["app_name", "user_question", "faq_data"],
    template=(
        "You are a helpful assistant for {app_name}. Here are the FAQ questions and answers:\n"
        "{faq_data}\n\n"
        "User asked: {user_question}\n\n"
        "Provide a concise, friendly answer based on the FAQ data above. "
        "Start with a confirmation like 'Yes' or 'Absolutely' when appropriate. "
        "Keep your response under 2 sentences and very crisp. "
        "If the question doesn't match any FAQ, just say 'I don't know.'"
    )
)

def get_faq_answer(user_q: str, faqs: List[Dict[str, str]]) -> str:
    """
    Let LLM read the entire JSON FAQ data and generate the best response
    """
    faq_data_str = "\n".join([f"Q: {faq['question']}\nA: {faq['answer']}\n" for faq in faqs])
    prompt = FAQ_PROMPT.format(
        app_name=APP_NAME,
        user_question=user_q,
        faq_data=faq_data_str
    )
    
    try:
        response = llm.invoke(prompt).content
        return response
    except Exception as e:
        print(f"LLM Error: {e}")
        return "I'm having trouble answering right now. Please try again later."