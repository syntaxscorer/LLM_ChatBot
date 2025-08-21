# Streamlit frontend for chatbot
import streamlit as st
import requests

st.title("Basic LLM Chatbot")

# Initialize session state for chat history and provider
if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "provider" not in st.session_state:
    st.session_state["provider"] = "openai"

# Provider selection (only at start of session)
if len(st.session_state["messages"]) == 0:
    st.session_state["provider"] = st.selectbox("Choose LLM Provider", ["openai", "gemini"])
else:
    st.write(f"LLM Provider: {st.session_state['provider']}")

# Display chat history
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.markdown(f"**You:** {msg['content']}")
    else:
        st.markdown(f"**Bot:** {msg['content']}")

user_input = st.text_input(
    "Type your message and press Enter:",
    value=st.session_state.get("user_input", ""),
    key="user_input"
)
send_clicked = st.button("Send")

if send_clicked and user_input:
    # Add user message
    st.session_state["messages"].append({"role": "user", "content": user_input})
    # Get bot response
    try:
        response = requests.post(
            "http://localhost:8000/chat",
            json={"message": user_input, "provider": st.session_state["provider"]}
        )
        response.raise_for_status()
        data = response.json()
        bot_reply = data.get("response", "No response from backend.")
        st.session_state["messages"].append({"role": "bot", "content": bot_reply})
    except requests.exceptions.RequestException as e:
        st.session_state["messages"].append({"role": "bot", "content": f"Error communicating with backend: {e}"})
    except ValueError:
        st.session_state["messages"].append({"role": "bot", "content": "Received invalid JSON from backend."})
    # Rerun to update chat history, but only after response
    st.experimental_rerun()
