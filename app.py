
import streamlit as st
import requests


st.set_page_config(page_title="Chatbot OpenRouter", page_icon="🤖")
st.title("🤖 Chatbot AI dengan OpenRouter")


if "messages" not in st.session_state:
    st.session_state.messages = []


def get_openrouter_response(user_input):
    api_key = st.secrets["OPENROUTER_API_KEY"]
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://your-app-url.com",  # ganti dengan URL kamu kalau di-deploy
        "X-Title": "Chatbot Streamlit OpenRouter"
    }
    body = {
        "model": "openai/gpt-3.5-turbo",
        "messages": st.session_state.messages,
    }

    response = requests.post(url, headers=headers, json=body)
    
    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        st.error("Gagal ambil respons dari OpenRouter.")
        st.stop()


for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.markdown(f"**Kamu:** {msg['content']}")
    else:
        with st.chat_message("assistant"):
            st.markdown(f"**Bot:** {msg['content']}")

prompt = st.chat_input("Ketik sesuatu...")
if prompt:
    
    with st.chat_message("user"):
        st.markdown(f"**Kamu:** {prompt}")
    st.session_state.messages.append({"role": "user", "content": prompt})

    
    response = get_openrouter_response(prompt)

    
    with st.chat_message("assistant"):
        st.markdown(f"**Bot:** {response}")
    st.session_state.messages.append({"role": "assistant", "content": response})

