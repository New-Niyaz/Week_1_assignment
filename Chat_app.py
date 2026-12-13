import streamlit as st
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "HuggingFaceTB/SmolLM2-360M-Instruct"

st.set_page_config(page_title="Local SmolLM2 Chat", page_icon="🤖")
st.title("🤖 Local SmolLM2-360M Chat")
st.caption("Running 100% locally on your CPU via Hugging Face Transformers")


# Load model & tokenizer once and cache in memory across reruns
@st.cache_resource
def load_model():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    model = AutoModelForCausalLM.from_pretrained(MODEL_ID)
    return tokenizer, model


with st.spinner("Loading SmolLM2-360M from local cache..."):
    tokenizer, model = load_model()

# Sidebar controls for generation tuning
with st.sidebar:
    st.header("Model Settings")
    max_tokens = st.slider("Max New Tokens", min_value=30, max_value=250, value=120)
    temperature = st.slider("Temperature", min_value=0.1, max_value=1.2, value=0.7, step=0.1)
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render existing conversation messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input box at the bottom
if prompt := st.chat_input("Ask SmolLM2 anything..."):
    # 1. Show and save user prompt
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Generate assistant reply
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Pass recent conversation turns (last 6 messages to stay fast on CPU)
            recent_messages = st.session_state.messages[-6:]
            input_text = tokenizer.apply_chat_template(
                recent_messages,
                tokenize=False,
                add_generation_prompt=True,
            )
            inputs = tokenizer(input_text, return_tensors="pt")

            outputs = model.generate(
                **inputs,
                max_new_tokens=max_tokens,
                temperature=temperature,
                do_sample=True,
            )

            reply = tokenizer.decode(
                outputs[0][inputs["input_ids"].shape[-1] :],
                skip_special_tokens=True,
            )
            st.markdown(reply)

    # 3. Save assistant reply to session history
    st.session_state.messages.append({"role": "assistant", "content": reply})