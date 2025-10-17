import streamlit as st
import uuid
import io
from lib.chat import handle_message, conversation_history

try:
    import PyPDF2
    HAS_PYPDF2 = True
except Exception:
    HAS_PYPDF2 = False

st.set_page_config(
    page_title="Document Chat AI (Local)",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Session State
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "doc_text" not in st.session_state:
    st.session_state.doc_text = ""
if "doc_name" not in st.session_state:
    st.session_state.doc_name = None

# Ensure session copy of messages mirrors global conversation_history
if "messages" not in st.session_state:
    st.session_state.messages = list(conversation_history)
else:
    if len(st.session_state.messages) != len(conversation_history):
        st.session_state.messages = list(conversation_history)


def extract_pdf_text(file_bytes: bytes) -> str:
    if not HAS_PYPDF2:
        return "(PyPDF2 not installed)"
    reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
    pages = []
    for page in reader.pages:
        try:
            pages.append(page.extract_text() or "")
        except Exception:
            pages.append("")
    return "\n".join(pages)

# Sidebar

uploaded_file = st.sidebar.file_uploader("Select PDF Document", type=["pdf"])

# Process newly uploaded file
if uploaded_file is not None and (st.session_state.doc_name != uploaded_file.name):
    file_bytes = uploaded_file.read()
    with st.spinner("Extracting text from PDF..."):
        st.session_state.doc_text = extract_pdf_text(file_bytes)
    st.session_state.doc_name = uploaded_file.name
    st.sidebar.success(f"Loaded '{uploaded_file.name}'")

if st.sidebar.button("Clear Document", type="secondary"):
    st.session_state.doc_text = ""
    st.session_state.doc_name = None
    st.sidebar.info("Document cleared.")

st.sidebar.markdown("---")
st.sidebar.markdown(f"**Session ID:** `{st.session_state.session_id[:8]}...`")
st.sidebar.markdown(f"**Messages:** {len(st.session_state.messages)}")
if st.session_state.doc_name:
    st.sidebar.markdown(f"**Document:** {st.session_state.doc_name}")

if st.sidebar.button("Clear Chat", type="secondary"):
    conversation_history.clear()
    st.session_state.messages = []
    st.rerun()

# Main
st.title("📄 Document Chat AI (Local Mode)")
if st.session_state.doc_name:
    st.caption(f"Chatting about: {st.session_state.doc_name}")
else:
    st.caption("Upload a PDF to enable grounded chat.")

chat_container = st.container()
with chat_container:
    for idx, message in enumerate(st.session_state.messages):
        # hide the message in position 0
        if idx == 0:
            continue
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Only show chat input when a document is loaded
prompt = None
if not st.session_state.doc_name:
    st.info("Please upload a PDF in the sidebar to start chatting.")
    prompt = st.chat_input("Ask (no document context will be used)...")
else:
    prompt = st.chat_input("Ask something about the document...")

if prompt:

    # Add the user message immediately

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Generating response..."):
            # Ignore retrieval; we pass full document now
            response = handle_message(
                user_message=prompt,
                full_doc_text=st.session_state.doc_text,
            )
            st.markdown(response)
            # Add the response to the conversation history
            st.session_state.messages = list(conversation_history)
            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })
            st.rerun()
