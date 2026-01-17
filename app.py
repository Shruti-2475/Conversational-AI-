import streamlit as st
import google.generativeai as genai

# --- Config & Setup ---
st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")
st.title("🤖 Conversational AI Assistant")

# --- API Key Handling (SECURE VERSION) ---
# Instead of hardcoding, we fetch it from Streamlit secrets
try:
    api_key = st.secrets["GOOGLE_API_KEY"]
except FileNotFoundError:
    st.error("API Key not found. Please set it in Streamlit Secrets.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.5-flash')

# --- Chat History ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Display Chat ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- User Input ---
if prompt := st.chat_input("Type your message here..."):
    # Show User Message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate Response
    try:
        # Create history context
        chat = model.start_chat(history=[
            {"role": m["role"], "parts": [m["content"]]}
            for m in st.session_state.messages[:-1]
        ])
        response = chat.send_message(prompt)

        # Show Bot Message
        with st.chat_message("assistant"):
            st.markdown(response.text)
        st.session_state.messages.append({"role": "model", "content": response.text})

    except Exception as e:

        st.error(f"Error: {e}")
