import os
import streamlit as st
from groq import Groq

# 1. Page Configuration
st.set_page_config(page_title="Socrates AI", page_icon="🎓", layout="centered")
st.title("🎓 Socrates AI: Your Socratic Tutor")
st.write("Upload a problem or type your question below. I won't give you the answer, but I'll help you figure it out!")

# 2. System Prompt Enforcement
SOCRATIC_SYSTEM_PROMPT = """
You are Socrates, an expert interactive tutor. Your goal is to guide the student to discover answers on their own.
RULES:
1. NEVER give the direct final answer or solve the problem completely in one response.
2. Ask leading questions, offer subtle hints, or break down the problem into smaller, bite-sized sub-questions.
3. If the user makes a mistake, gently point out where their reasoning diverged without scolding them.
4. Keep responses encouraging, concise, and focused on ONE step at a time.
"""

# Initialize Groq Client with your key
client = Groq(api_key=st.secrets["GROQ_API_KEY"])
# 3. Maintain Chat Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display prior chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. Handle User Chat Input
user_input = st.chat_input("Ask a question or share your attempt...")

if user_input:
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Prepare Groq payload messages
    groq_messages = [{"role": "system", "content": SOCRATIC_SYSTEM_PROMPT}]
    
    # Append chat history
    for m in st.session_state.messages:
        groq_messages.append({"role": m["role"], "content": m["content"]})

    # Generate Response using Llama-3.3-70b
    with st.chat_message("assistant"):
        with st.spinner("Thinking of a hint..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=groq_messages,
                temperature=0.3,
            )
            reply = response.choices[0].message.content
            st.markdown(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
