import ollama
import streamlit as st

MODEL_NAME = "qwen2.5:0.5b"

st.set_page_config(page_title="Local Qwen 2.5 Chat", page_icon="⚡")
st.title("⚡ Local Qwen 2.5 (0.5B) Chat")
st.caption("Powered by Ollama running locally on your machine")

with st.sidebar:
    st.header("Model Settings")
    temperature = st.slider("Temperature", 0.1, 1.2, 0.7, 0.1)
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask Qwen 2.5 anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        def stream_response():
            stream = ollama.chat(
                model=MODEL_NAME,
                messages=st.session_state.messages[-6:],
                options={"temperature": temperature},
                stream=True,
            )
            for chunk in stream:
                yield chunk["message"]["content"]

        reply = st.write_stream(stream_response())

    st.session_state.messages.append({"role": "assistant", "content": reply})