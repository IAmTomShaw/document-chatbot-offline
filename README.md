# Document Chat AI (Local)

An offline Streamlit app that lets you upload a PDF and chat with its contents using a locally hosted AI model (Foundry Local). The app extracts text from a PDF and sends user messages plus the document content to a local LLM via the Foundry Local manager.

Credit: Tom Shaw

## ⚠️ Important Requirements

### Windows AI Foundry Local (required)
This project expects a Foundry Local deployment on your laptop. Install Windows AI Foundry Local before running the app:

- Source / repo: https://aka.ms/Git/FoundryLocal

Ensure Foundry Local is running and reachable from the machine where you run the Streamlit app.

### Other requirements
- Python 3.8+
- Streamlit
- PyPDF2 (optional — required for PDF text extraction)
- openai-compatible client used with Foundry Local (this project uses an OpenAI-compatible client)

Verify Python:
```powershell
python --version
```

Install PyPDF2 if you want PDF extraction to work:
```powershell
pip install PyPDF2
```

## 🚀 Features

- Upload a PDF and extract text locally
- Chat UI (Streamlit) that sends the full document to a local LLM
- Uses Foundry Local manager to obtain model endpoint and API key
- Keeps conversation history during the Streamlit session

## 📋 Prerequisites

- Foundry Local running on your laptop (see links above)
- Appropriate model deployed to Foundry Local
- Python environment with project dependencies installed

## ⚙️ Environment Setup

Create a Python virtual environment and install dependencies:
```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

If you don't have a requirements.txt, at minimum install:
```powershell
pip install streamlit PyPDF2 openai
# plus any client libs required by FoundryLocalManager (see lib/chat.py)
```

## 🔧 Installation & Run (Windows)

1. Clone or copy this repository to your machine:

2. Ensure Foundry Local is installed and running (see link above).

3. Create and activate a venv, install dependencies (see previous section).

4. Run the Streamlit app:
```powershell
streamlit run main.py
```

5. Open your browser to the Streamlit URL (typically http://localhost:8501).

## 🗂 Project Structure

- main.py — Streamlit UI, PDF upload, session state
- lib/chat.py — Foundry Local manager usage, message handling, calls local model
- requirements.txt — Python dependencies (if present)

## 🛠 Usage

1. Start Foundry Local and ensure a model (e.g., phi-3.5-mini) is deployed.
2. Start the Streamlit app: streamlit run main.py
3. Upload a PDF in the sidebar.
4. Ask questions in the chat input — the assistant will use only the provided document content.

## 🔍 Troubleshooting

- "PyPDF2 not installed" — install PyPDF2 to enable PDF extraction.
- Foundry Local connection errors — confirm Foundry Local is running and the endpoint/api key returned by FoundryLocalManager are valid.
- Model not found — verify model alias used in lib/chat.py matches a deployed model in Foundry Local.
- Streamlit issues — check console/terminal for error tracebacks.

## Contributing

- Fork the repo, create a branch, make changes, and submit a PR.
- Keep Foundry Local-related configuration minimal and document any environment settings.

## Support & Notes

- This is a local/demo project intended for use with a local Foundry deployment.
- For Foundry Local installation and troubleshooting consult the official Windows AI Foundry Local docs linked above.

---

## 📝 License

This project is licensed under the MIT License.

---

Built with ❤️ by [Tom Shaw](https://tomshaw.dev)