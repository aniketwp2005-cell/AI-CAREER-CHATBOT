import streamlit as st
import time

st.set_page_config(page_title="AI Chatbot", page_icon="🤖", layout="centered")

# 🎨 Styling
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 AI Career Chatbot")
st.markdown("### 🎓 Your Personal Career Guidance Assistant")

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    st.write("AI Career Assistant")
    st.write("Built with Streamlit 🚀")

# Clear chat
if st.button("🧹 Clear Chat"):
    st.session_state.chat = []

# memory
if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.chat_input("Type your message...")

# 🤖 Smart response
def get_response(user):
    user = user.lower()

    if "coding" in user:
        return "💻 You can explore Web Development, App Development, or AI/ML!"
    
    elif "ai" in user:
        return "🤖 Start with Python → Machine Learning → Deep Learning"
    
    elif "career" in user:
        return "📊 Tell me your interests so I can guide you better!"
    
    elif "hello" in user:
        return "👋 Hey! I'm your career assistant!"
    
    else:
        return "✨ Tell me more about your interests!"

# ✨ Typing animation
def type_text(text):
    placeholder = st.empty()
    typed = ""
    for char in text:
        typed += char
        placeholder.markdown(typed)
        time.sleep(0.02)

# chat logic
if user_input:
    st.session_state.chat.append(("user", user_input))

    bot_response = get_response(user_input)
    st.session_state.chat.append(("assistant", bot_response))

# display chat
for role, msg in st.session_state.chat:
    with st.chat_message(role):
        if role == "assistant":
            type_text(msg)
        else:
            st.write(msg)