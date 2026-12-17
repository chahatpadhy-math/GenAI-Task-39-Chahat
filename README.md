---
title: GenAI Text Assistant
emoji: ✨
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: 1.42.2
app_file: app.py
pinned: false
---

# GenAI Text Assistant

A simple Generative AI application built with Streamlit and Google's open-source
[FLAN-T5-small](https://huggingface.co/google/flan-t5-small) model.

## Features
- Summarize text
- Rewrite text in simple English
- Generate text from an instruction

## Run locally

Use Python 3.10 or 3.11 for a predictable setup.

```bash
python -m venv venv
```

Windows:
```cmd
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

Install packages and start the app:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The model is downloaded automatically on first use. No paid API key is required.
The first launch can take several minutes and requires an internet connection.

## Deploy on Streamlit Community Cloud
1. Push this project to a GitHub repository.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Select the repository, branch, and `app.py`.
4. Deploy and wait for the build to finish.
5. Open the app URL and test all three tasks.

## Deploy on Hugging Face Spaces
1. Create a new Space at https://huggingface.co/new-space.
2. Select the Streamlit SDK if it is available for your account.
3. Connect the GitHub repository or upload the project files.
4. Ensure `README.md`, `app.py`, and `requirements.txt` are at the repository root.
5. Wait for the Space to build, then test all three tasks.

Platform availability and supported SDK options can change. If the Streamlit SDK
is not offered in the Space creation screen, do not silently choose another SDK:
check the current assignment instructions with your instructor before proceeding.

## Notes and limitations
- This is a small CPU-oriented demonstration model; generation may be slow on free hosting.
- The first run downloads model files from Hugging Face.
- Free hosting may have memory, CPU, build-time, and sleep limitations.
- AI output can be incorrect or misleading. Review outputs before relying on them.
- Do not enter confidential or personal information.

## Model
`google/flan-t5-small` (open-source model hosted on Hugging Face).
