import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

MODEL_NAME = "google/flan-t5-small"

st.set_page_config(page_title="GenAI Text Assistant", page_icon="✨", layout="centered")

@st.cache_resource(show_spinner="Downloading and loading the AI model (first launch may take a few minutes)...")
def load_model():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
    model.eval()
    return tokenizer, model

def run_model(task, text, max_new_tokens):
    tokenizer, model = load_model()
    prompts = {
        "Summarize": f"Summarize the following text clearly and briefly:\n\n{text}",
        "Rewrite in simple English": f"Rewrite the following text in simple, clear English while keeping the original meaning:\n\n{text}",
        "Generate text": f"Write a helpful response based on this instruction:\n\n{text}",
    }
    inputs = tokenizer(
        prompts[task],
        return_tensors="pt",
        truncation=True,
        max_length=512
    )
    with torch.inference_mode():
        output = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            num_beams=4,
            early_stopping=True
        )
    return tokenizer.decode(output[0], skip_special_tokens=True)

st.title("✨ GenAI Text Assistant")
st.write("A simple text assistant powered by the open-source **FLAN-T5-small** model.")
st.info("The model is downloaded automatically the first time the app runs. No paid API key is required.")

task = st.selectbox(
    "Choose a task",
    ["Summarize", "Rewrite in simple English", "Generate text"]
)
if task == "Generate text":
    placeholder = "Example: Write a short professional email requesting a meeting."
    label = "Enter your instruction"
else:
    placeholder = "Paste the text you want the model to process here..."
    label = "Enter your text"

user_text = st.text_area(label, height=220, placeholder=placeholder)
max_tokens = st.slider("Maximum output length", min_value=32, max_value=200, value=100, step=8)

if st.button("Generate", type="primary", use_container_width=True):
    if not user_text.strip():
        st.warning("Please enter some text or an instruction first.")
    else:
        try:
            with st.spinner("Generating response..."):
                result = run_model(task, user_text.strip(), max_tokens)
            st.subheader("AI Output")
            st.write(result if result else "The model returned an empty response. Please try a different input.")
        except Exception as exc:
            st.error("The model could not complete the request.")
            st.caption("Technical details (useful when troubleshooting):")
            st.code(str(exc))

with st.expander("About this project"):
    st.write(
        "This project demonstrates a small open-source text-to-text model in a "
        "Streamlit web application. It can summarize, rewrite, and generate text. "
        "Outputs may be inaccurate, so review them before using."
    )
    st.markdown(f"**Model:** [{MODEL_NAME}](https://huggingface.co/{MODEL_NAME})")
