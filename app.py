"""ShopEasy support chatbot: the chat page."""
import groq
import streamlit as st

import config
from llm import generate_answer
from rag import Retriever

st.set_page_config(page_title=f"{config.SHOP_NAME} Support", page_icon="🛍️")


@st.cache_resource(show_spinner="Loading the shop's documents...")
def get_retriever():
    return Retriever()


def show_message(message):
    with st.chat_message(message["role"]):
        # Escape $ so that prices are not displayed as math formulas
        st.markdown(message["content"].replace("$", "\\$"))
        if message.get("sources"):
            st.caption("Source: " + ", ".join(message["sources"]))


def answer_question(question, api_key):
    chunks = get_retriever().search(question)
    if not chunks:
        return config.NOT_FOUND, []
    try:
        return generate_answer(api_key, question, chunks)
    except groq.RateLimitError:
        return "I'm getting a lot of questions right now. Please try again in a minute.", []
    except groq.GroqError as error:
        print("Groq error:", error)  # visible in the app logs only
        return "Sorry, something went wrong. Please try again shortly.", []


st.title(f"🛍️ {config.SHOP_NAME} Support")
st.caption("Ask about delivery, returns and refunds, payments, orders or warranty.")

try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error("GROQ_API_KEY is missing. Add it in the app's Secrets settings.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    show_message(message)

question = st.chat_input("Type your question", max_chars=config.MAX_QUESTION_CHARS)
if question and question.strip():
    user_message = {"role": "user", "content": question.strip()}
    st.session_state.messages.append(user_message)
    show_message(user_message)

    with st.spinner("Searching the shop's documents..."):
        answer, sources = answer_question(question.strip(), api_key)

    reply = {"role": "assistant", "content": answer, "sources": sources}
    st.session_state.messages.append(reply)
    show_message(reply)
