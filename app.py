import json
import random
from typing import List, Dict
import streamlit as st
from faq_llm import load_faqs, get_faq_answer

# HF_AVAILABLE = False
try:
    from transformers import pipeline  
    HF_AVAILABLE = True
except Exception:
    HF_AVAILABLE = False

APP_NAME = "PopTalk"

INTENTS = ["greeting", "faq_query", "small_talk", "fallback"]

GREETING_WORDS = {
    "hi", "hello", "hey", "hiya", "yo", "hola", "namaste", "good morning", "good evening", "good afternoon"
}
SMALL_TALK_PATTERNS = [
    "how are you", "how r u", "what's up", "whats up", "tell me a joke", "joke", "bored", "sing a song",
]
FAQ_HINT_WORDS = {
    "poptalk", "account", "password", "login", "signup", "delete", "privacy", "story", "stories", "post",
    "report", "spam", "username", "settings", "profile", "feed", "notifications", "email", "reset", 
    "inappropriate", "content", "live", "stream", "worldwide", "available", "country"
}
QUESTION_WORDS = {"how", "what", "when", "where", "why", "can", "does", "do", "is", "are"}


def detect_intent(text: str) -> str:
    t = (text or "").strip().lower()
    if not t:
        return "fallback"

    for g in GREETING_WORDS:
        if t == g or t.startswith(g + " ") or (g in {"good morning", "good evening", "good afternoon"} and g in t):
            return "greeting"

    if any(p in t for p in SMALL_TALK_PATTERNS):
        return "small_talk"

    if any(w in t for w in FAQ_HINT_WORDS) or any(t.startswith(qw + " ") or t.split(" ")[0] == qw for qw in QUESTION_WORDS):
        return "faq_query"

    
    if HF_AVAILABLE:
        try:
            zsc = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
            res = zsc(text, candidate_labels=INTENTS)
            label = res["labels"][0]
            if res["scores"][0] < 0.45:
                return "fallback"
            return label
        except Exception:
            pass

    return "fallback"

GREET_RESPONSES = [
    f"Hey there! I'm the {APP_NAME} FAQ bot. Ask me anything about {APP_NAME}.",
    f"Hello! Need help with {APP_NAME}? I'm here to answer FAQs.",
]
SMALL_TALK_RESPONSES = [
    "I'm just lines of code, but I'm feeling helpful!",
    "Why did the computer show up at work late? It had a hard drive!",
    "I'm great—running at the speed of thought.",
]
FALLBACK_RESPONSES = [
    "Hmm, I'm not sure about that. Try asking about account, stories, privacy, or password.",
    "I don't know that yet. You can ask me how to reset password, delete account, or report abuse.",
]


def route_query(user_text: str, faqs: List[Dict[str, str]]) -> str:
    intent = detect_intent(user_text)
    if intent == "greeting":
        return random.choice(GREET_RESPONSES)
    elif intent == "small_talk":
        return random.choice(SMALL_TALK_RESPONSES)
    elif intent == "faq_query":
        return get_faq_answer(user_text, faqs)
    else:
        return random.choice(FALLBACK_RESPONSES)



st.set_page_config(page_title=f"{APP_NAME} FAQ Chatbot", layout="centered")
st.title(f"{APP_NAME}  FAQ Chatbot")
st.caption("Intent-aware routing → Accurate matching + Natural responses → Predefined small talk & greetings")

faqs = load_faqs()


if "chat" not in st.session_state:
    st.session_state.chat: List[Dict[str, str]] = []


for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


user_input = st.chat_input(placeholder=f"Ask me about {APP_NAME}… e.g., 'How do I reset my password?' or say 'hi'")
if user_input:
    st.session_state.chat.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    bot_reply = route_query(user_input, faqs)
    st.session_state.chat.append({"role": "assistant", "content": bot_reply})

    with st.chat_message("assistant"):
        st.markdown(bot_reply)

st.divider()
st.markdown(
    "**Tips:** Try: `Hi`, `How do I reset my PopTalk password?`, `Can I report inappropriate content?`, `tell me a joke`."
)