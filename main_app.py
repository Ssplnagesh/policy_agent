# import streamlit as st
# import os
# from modules.pdf_reader import extract_text_from_pdf
# from modules.text_chunker import chunk_text
# from modules.vector_db import init_chroma, store_embeddings, query_chunks
# from modules.llm_engine import get_llm_answer
# from modules.utils import save_uploaded_file, load_env
# from modules.rag_pipeline import build_context
# from modules.rag_pipeline import reasoning_layer
# load_env()

# st.set_page_config(page_title="Policy Agent", page_icon="🤖", layout="wide")
# st.title("📄 Intelligent Policy Agent (GPT-4o-mini + ChromaDB)")


 

# # Initialize vector DB
# db = init_chroma()

# # Sidebar upload
# st.sidebar.header("📤 Upload PDF Document")
# uploaded_file = st.sidebar.file_uploader("Choose a PDF file", type=["pdf"])

# if uploaded_file:
#     file_path = save_uploaded_file(uploaded_file)
#     st.success(f"✅ Uploaded: {uploaded_file.name}")

#     # Extract text
#     with st.spinner("Extracting text from PDF..."):
#         text = extract_text_from_pdf(file_path)

#     # Chunk text
#     with st.spinner("Creating semantic chunks..."):
#         chunks = chunk_text(text)

#     # Store in vector DB
#     with st.spinner("Storing embeddings in ChromaDB..."):
#         store_embeddings(db, chunks, file_path)

#     st.success("✅ Document processed and stored successfully!")

# st.divider()
# st.subheader("💬 Ask a Question about the Uploaded Document")

# query = st.text_input("Enter your question:")
# if st.button("Get Answer") and query:
#     with st.spinner("Thinking..."):
#         docs = query_chunks(db, query)
#         context = build_context(docs)
#         # answer = get_llm_answer(query, context)
#         answer = reasoning_layer(query, context)
#     st.markdown("### 🧠 Answer:")
#     st.write(answer)



# import streamlit as st
# import os
# import streamlit_authenticator as stauth
# from modules.pdf_reader import extract_text_from_pdf
# from modules.text_chunker import chunk_text
# from modules.vector_db import init_chroma, store_embeddings, query_chunks
# from modules.llm_engine import get_llm_answer
# from modules.utils import save_uploaded_file, load_env
# from modules.rag_pipeline import build_context
# from modules.rag_pipeline import reasoning_layer
# load_env()

# st.set_page_config(page_title="Policy Agent", page_icon="🤖", layout="wide")

# # -------------------- SESSION STATE --------------------
# if "logged_in" not in st.session_state:
#     st.session_state.logged_in = False

# # -------------------- LOGIN CREDENTIALS --------------------
# names = ["Admin"]
# usernames = ["admin"]
# passwords = ["1234"]

# credentials = {
#     "usernames": {
#         usernames[0]: {"name": names[0], "password": passwords[0]}
#     }
# }

# authenticator = stauth.Authenticate(
#     credentials,
#     "policy_agent_cookie",
#     os.getenv("AUTH_COOKIE_KEY"),
#     1
# )

# # -------------------- CUSTOM LOGIN UI + CHAT BUBBLE CSS --------------------
# st.markdown("""
#     <style>
#         /* 1. Full-screen background (Dark Gradient) */
#         .stApp {
#             background: linear-gradient(to bottom right, #1a2930, #001f3f, #004c4c); 
#             height: 100vh !important;
#             width: 100vw !important;
#             color: #f0f2f6; 
#             font-family: 'Segoe UI';
#         }

#         /* Hide Streamlit defaults */
#         #MainMenu, footer, header {visibility: hidden;}

#         /* Sidebar */
#         .st-emotion-cache-1cypcdb { 
#              background-color: #1a2930 !important;
#         }
        
#         .stSidebar {
#             color: #f0f2f6 !important;
#         }

#         .stFileUploader > div:first-child {
#             background-color: rgba(0, 0, 0, 0.2);
#             border: 1px dashed rgba(255, 255, 255, 0.5);
#             color: #f0f2f6;
#         }

#         .main {
#             background: linear-gradient(to bottom right, #1a2930, #001f3f, #004c4c) !important;
#         }

#         .block-container {
#             padding-top: 0rem !important;
#             padding-left: 1rem !important; 
#             padding-right: 1rem !important;
#             padding-bottom: 1rem !important;
#         }

#         /* Login UI */
#         .login-container {
#             max-width: 400px;
#             margin: 10vh auto 0 auto;
#             padding: 30px;
#             background-color: rgba(255, 255, 255, 0.08);
#             border-radius: 15px;
#             box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
#             backdrop-filter: blur(5px);
#         }

#         .login-header {
#             text-align: center;
#             color: #ffffff;
#             font-size: 1.8rem;
#             margin-bottom: 20px;
#             font-weight: 600;
#         }

#         .stTextInput > div > div > input {
#             border-radius: 8px !important;
#             padding: 10px 15px !important;
#             border: 1px solid rgba(255, 255, 255, 0.2) !important;
#             background-color: rgba(0, 0, 0, 0.2) !important;
#             color: #f0f2f6 !important;
#         }

#         .stButton button {
#             width: 100% !important;
#             height: 45px;
#             border-radius: 8px !important;
#             background-color: #007bff;
#             color: white;
#             font-weight: bold;
#             margin-top: 15px;
#         }

#         .stButton button:hover {
#             background-color: #0056b3;
#         }

#         label {
#             color: #f0f2f6 !important;
#         }

#         /* ---------------- CHAT BUBBLES ADDED ---------------- */
#         .user-bubble {
#             background-color: #007bff;
#             color: white;
#             padding: 12px 15px;
#             border-radius: 12px;
#             margin: 8px 0;
#             width: fit-content;
#             max-width: 80%;
#             margin-left: auto;
#             box-shadow: 0 2px 6px rgba(0,0,0,0.3);
#         }

#         .bot-bubble {
#             background-color: rgba(255, 255, 255, 0.15);
#             color: #f0f2f6;
#             padding: 12px 15px;
#             border-radius: 12px;
#             margin: 8px 0;
#             width: fit-content;
#             max-width: 80%;
#             margin-right: auto;
#             box-shadow: 0 2px 6px rgba(0,0,0,0.3);
#         }

#     </style>
# """, unsafe_allow_html=True)


# # -------------------- IF NOT LOGGED IN → SHOW LOGIN PAGE --------------------
# if not st.session_state.logged_in:

#     st.markdown('<div class="login-container">', unsafe_allow_html=True)
#     st.markdown('<div class="login-header">Log in</div>', unsafe_allow_html=True)

#     name, authentication_status, username = authenticator.login(
#         fields={"Form name": "Login"}
#     )

#     if authentication_status:
#         st.session_state.logged_in = True
#         st.rerun()

#     elif authentication_status == False:
#         st.error("❌ Incorrect username or password")

#     elif authentication_status is None:
#         st.warning("🔑 Enter username & password")

#     st.markdown("</div>", unsafe_allow_html=True)
#     st.stop()


# # -------------------- MAIN CHATBOT PAGE --------------------
# st.title("🤖 Policy Agent – Intelligent Document Chatbot")

# # Initialize vector DB
# db = init_chroma()

# # Sidebar upload
# st.sidebar.header("Upload PDF Document")
# uploaded_file = st.sidebar.file_uploader("Choose a PDF file", type=["pdf"])

# if uploaded_file:
#     file_path = save_uploaded_file(uploaded_file)
#     st.success(f"✅ Uploaded: {uploaded_file.name}")

#     with st.spinner("Extracting text from PDF..."):
#         text = extract_text_from_pdf(file_path)

#     with st.spinner("Creating semantic chunks..."):
#         chunks = chunk_text(text)

#     with st.spinner("Storing embeddings in ChromaDB..."):
#         store_embeddings(db, chunks, file_path)

#     st.success("✅ Document processed and stored successfully!")

# st.divider()
# st.subheader("💬 Ask a Question about the Uploaded Document")

# query = st.text_input("Enter your question:")

# if st.button("Get Answer") and query:
#     with st.spinner("Thinking..."):
#         docs = query_chunks(db, query)
#         context = build_context(docs)
#         answer = reasoning_layer(query, context)

#     # ---------------- CHAT BUBBLES (ADDED) ----------------
#     st.markdown(
#         f"""<div class="user-bubble">🧑‍💻 <b>You:</b> {query}</div>""",
#         unsafe_allow_html=True,
#     )

#     st.markdown(
#         f"""<div class="bot-bubble">🤖 <b>Agent:</b> {answer}</div>""",
#         unsafe_allow_html=True,
#     )











# import streamlit as st
# import os
# import streamlit_authenticator as stauth
# from modules.pdf_reader import extract_text_from_pdf
# from modules.text_chunker import chunk_text
# from modules.vector_db import init_chroma, store_embeddings, query_chunks
# from modules.utils import save_uploaded_file, load_env
# from modules.rag_pipeline import build_context
# from modules.rag_pipeline import reasoning_layer

# load_env()

# # -----------------------------------------------------
# # PAGE CONFIG
# # -----------------------------------------------------
# st.set_page_config(page_title="Policy Agent", page_icon="🤖", layout="wide")

# # -----------------------------------------------------
# # SESSION STATE
# # -----------------------------------------------------
# if "logged_in" not in st.session_state:
#     st.session_state.logged_in = False


# uploaded_file = st.file_uploader(
#     "Choose a PDF file to upload", 
#     type=["pdf"], 
#     accept_multiple_files=False
# )
# # --------------------

# # 4. ✅ Display the Status Box (Conditional on Upload)
# if uploaded_file is not None:
#     st.markdown('<div class="pdf-status-box">', unsafe_allow_html=True)
#     st.success(f"Uploaded: **{uploaded_file.name}**")

    
#     st.success("Document processed successfully!")
#     st.markdown('</div>', unsafe_allow_html=True)
# # --------------------

# # chat history start
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []


# # -----------------------------------------------------
# # LOGIN CONFIG
# # -----------------------------------------------------
# names = ["Admin"]
# usernames = ["admin"]
# passwords = ["1234"]

# credentials = {
#     "usernames": {
#         usernames[0]: {"name": names[0], "password": passwords[0]}
#     }
# }

# authenticator = stauth.Authenticate(
#     credentials,
#     "policy_agent_cookie",
#     os.getenv("AUTH_COOKIE_KEY"),
#     1
# )

# # -----------------------------------------------------
# # CUSTOM UI + CSS
# # -----------------------------------------------------
# st.markdown("""
# <style>

# .stApp {
#     background: white !important;
#     color: black !important;
#     font-family: 'Segoe UI';
# }

# /* Remove Streamlit default top padding */
# .block-container {
#     padding-top: 0rem !important;
#     margin-top: 0rem !important;
# }

# /* Hide menu/footer */
# #MainMenu, footer, header {visibility: hidden;}

# /* Sidebar white background */
# .stSidebar {
#     background: #f8f9fa !important;
# }

# /* Success message spacing */
# .stAlert {
#     margin-top: 0.5rem !important;
#     margin-bottom: 0.5rem !important;
# }

# /* Input white mode */
# .stTextInput > div > div > input {
#     background: #f1f1f1 !important;
#     color: black !important;
# }

# /* Chat bubbles remain same (if needed) */
# .chat-bubble-user {
#     background-color: #0d6efd;
#     color: white;
#     padding: 12px 16px;
#     border-radius: 18px;
#     max-width: 70%;
#     margin: 8px 0;
#     margin-left: auto;
#     text-align: right;
# }

# .chat-bubble-ai {
#     background-color: #e9ecef;
#     color: black;
#     padding: 12px 16px;
#     border-radius: 18px;
#     max-width: 70%;
#     margin: 8px 0;
#     margin-right: auto;
# }





# .login-container {
#     max-width: 380px !important;       /* Full login box size */
#     margin: 5vh auto 0 auto !important;
#     padding: 30px;
# }

# /* Username + Password fields */
# div[data-testid="stTextInput"] {
#     width: 300px !important;
#     margin-left: auto !important;
#     margin-right: auto !important;
# }

# div[data-testid="stPassword"] {
#     width: 300px !important;
#     margin-left: auto !important;
#     margin-right: auto !important;
# }

# .stAlert {
#     max-width: 400px !important;
#     margin-left: auto !important;
#     margin-right: auto !important;
#     border-radius: 8px !important;
# }
# form h2 {
#     display: none !important;
# } 
   


                           
# </style>
# """, unsafe_allow_html=True)


# # -----------------------------------------------------
# # LOGIN PAGE
# # -----------------------------------------------------
# if not st.session_state.logged_in:

#     st.markdown('<div class="login-container">', unsafe_allow_html=True)
#     # st.markdown('<div class="login-header">Log in</div>', unsafe_allow_html=True)
#     st.markdown("<h2 style='text-align:center; margin-bottom:20px;'>Login Page</h2>",
#             unsafe_allow_html=True)


#     name, authentication_status, username = authenticator.login(fields={"Form name": "Login"})

#     if authentication_status:
#         st.session_state.logged_in = True
#         st.rerun()
#     elif authentication_status == False:
#         st.error("❌ Incorrect username or password")
#     elif authentication_status is None:
#         st.warning("🔑 Enter username & password")

#     st.markdown("</div>", unsafe_allow_html=True)
#     st.stop()


# # -----------------------------------------------------
# # MAIN CHATBOT PAGE
# # -----------------------------------------------------

# st.title("🤖 Policy Agent – Intelligent Document Chatbot")

# # Init vector DB
# db = init_chroma()

# # PDF upload
# st.sidebar.header("📤 Upload PDF Document")
# uploaded_file = st.sidebar.file_uploader("Choose a PDF file", type=["pdf"])

# if uploaded_file:
#     file_path = save_uploaded_file(uploaded_file)
#     st.success(f"✅ Uploaded: {uploaded_file.name}")

#     with st.spinner("Extracting text..."):
#         text = extract_text_from_pdf(file_path)

#     with st.spinner("Chunking text..."):
#         chunks = chunk_text(text)

#     with st.spinner("Storing embeddings..."):
#         store_embeddings(db, chunks, file_path)

#     st.success("✅ Document processed successfully!")

# st.divider()
# # st.subheader("💬 Ask a Question")

# # -----------------------------------------------------
# # CHAT INPUT BOX
# # -----------------------------------------------------



# user_msg = st.chat_input("Write your message...")

# if user_msg:
#     # 1. Save user message
#     st.session_state.chat_history.append(("user", user_msg))

#     # 2. AI answer
#     docs = query_chunks(db, user_msg)
#     context = build_context(docs)
#     answer = reasoning_layer(user_msg, context)

#     # 3. Save AI reply
#     st.session_state.chat_history.append(("ai", answer))

#     st.rerun()



# # -----------------------------------------------------
# # SHOW CHAT HISTORY
# # -----------------------------------------------------
# # st.write("### Chat")

# for role, message in st.session_state.chat_history:
#     if role == "user":
#         st.markdown(f"<div class='chat-bubble-user'>{message}</div>", unsafe_allow_html=True)
#     else:
#         st.markdown(f"<div class='chat-bubble-ai'>{message}</div>", unsafe_allow_html=True)



import streamlit as st
import os
import streamlit_authenticator as stauth

from modules.pdf_reader import extract_text_from_pdf
from modules.text_chunker import chunk_text
from modules.vector_db import init_chroma, store_embeddings, query_chunks
from modules.utils import save_uploaded_file, load_env
from modules.rag_pipeline import build_context, reasoning_layer

load_env()

# -----------------------------------------------------
# PAGE CONFIG
# -----------------------------------------------------
st.set_page_config(page_title="Policy Agent", page_icon="🤖", layout="wide")

# -----------------------------------------------------
# SESSION STATE
# -----------------------------------------------------


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# -----------------------------------------------------
# LOGIN CONFIG
# -----------------------------------------------------
names = ["Admin"]
usernames = ["admin"]
passwords = ["1234"]

credentials = {
    "usernames": {
        usernames[0]: {"name": names[0], "password": passwords[0]}
    }
}

authenticator = stauth.Authenticate(
    credentials,
    "policy_agent_cookie",
    os.getenv("AUTH_COOKIE_KEY"),
    1
)

# -----------------------------------------------------
# CUSTOM CSS
# -----------------------------------------------------
st.markdown("""
<style>




 /* NEW Streamlit Toolbar Hide (2025 updated IDs) */
 div[data-testid="stToolbar"] {
     display: none !important;
 }

 /* Hide the top-right deploy/share button */
 div[data-testid="stDecoration"] {
     display: none !important;
 }

 /* Remove padding reserved for toolbar */
 header { 
     height: 0px !important;
     visibility: hidden !important;
 }





            
.stApp {
    background: white !important;
    color: black !important;
    font-family: 'Segoe UI';
}

.block-container {
    padding-top: 0 !important;
}

/* PDF Upload Box */
.pdf-box {
    background:#f1f3f4; 
    padding:15px; 
    border-radius:12px; 
    border:1px solid #ccc;
    margin-bottom:12px;
}

/* Small Status Boxes */
.status-box {
    background:#e8f4ff;
    padding:10px;
    border-left:5px solid #3498db;
    border-radius:8px;
    margin-bottom:8px;
}

.success-box {
    background:#e6ffee;
    padding:10px;
    border-left:5px solid #2ecc71;
    border-radius:8px;
    margin-bottom:8px;
}

/* Chat Bubbles */
.chat-bubble-user {
    background-color: #0d6efd;
    color: white;
    padding: 12px 16px;
    border-radius: 18px;
    max-width: 70%;
    margin: 6px 0;
    margin-left: auto;
    text-align: right;
}

.chat-bubble-ai {
    background-color: #e9ecef;
    color: black;
    padding: 12px 16px;
    border-radius: 18px;
    max-width: 70%;
    margin: 6px 0;
    margin-right: auto;
}





/* Make Streamlit-authenticator login input boxes SMALL */
section[data-testid="stForm"] input {
    width: 50px !important;      
    max-width: 50px !important;
    padding: 6px !important;
    font-size: 14px !important;
    margin-left: auto !important;
    margin-right: auto !important;
    display: block !important;
}

/* Center labels also */
section[data-testid="stForm"] label {
    text-align: center !important;
    width: 60px !important;
    display: block !important;
    margin: 0 auto !important;
}

/* Login button small */
section[data-testid="stForm"] button {
    width: 50px !important;
    height: 35px !important;
    font-size: 14px !important;
    display: block !important;
    margin: 10px auto !important;
}



form h2 {display: none;}
</style>
""", unsafe_allow_html=True)


# -----------------------------------------------------
# LOGIN PAGE
# -----------------------------------------------------
if not st.session_state.logged_in:

    st.markdown("<div style='max-width:50px;margin:10vh auto;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center;'>Login Page</h2>", unsafe_allow_html=True)

    name, auth_status, username = authenticator.login(fields={"Form name": "Login"})

    if auth_status:
        st.session_state.logged_in = True
        st.rerun()

    elif auth_status == False:
        st.error("❌ Incorrect username or password")

    elif auth_status is None:
        st.warning("🔑 Enter username & password")

    st.markdown("</div>", unsafe_allow_html=True)
    st.stop()

# -------------------- LOGIN PAGE (Custom Simple Login) --------------------


# -----------------------------------------------------
# MAIN PAGE TITLE
# -----------------------------------------------------
st.markdown("<h1 style='text-align:center;margin-top:10px;'>🤖 Policy Agent </h1>",
            unsafe_allow_html=True)

db = init_chroma()


# -----------------------------------------------------
# LAYOUT → LEFT UPLOAD | RIGHT CHAT
# -----------------------------------------------------

left, right = st.columns([1, 2])


# -----------------------------------------------------
# LEFT SIDE → PDF UPLOAD
# -----------------------------------------------------

    

with left:
  
    st.markdown("<h3>📤 Upload PDF</h3>", unsafe_allow_html=True)
   

    uploaded_file = st.file_uploader("Choose PDF", type=["pdf"])

    if uploaded_file:

        # Box 1 → File name
        st.markdown(f"""
        <div class="success-box">
            <b>Uploaded:</b> {uploaded_file.name}
        </div>
        """, unsafe_allow_html=True)

        file_path = save_uploaded_file(uploaded_file)

        # Extract text
        with st.spinner("Extracting text..."):
            text = extract_text_from_pdf(file_path)

        # Chunk
        with st.spinner("Chunking text..."):
            chunks = chunk_text(text)

        # Store
        with st.spinner("Saving embeddings..."):
            store_embeddings(db, chunks, file_path)

        # Box 2 → Processing done
        st.markdown("""
        <div class="status-box">
            📘 Document processed successfully!
        </div>
        """, unsafe_allow_html=True)

    


# -----------------------------------------------------
# RIGHT SIDE → CHAT AREA
# -----------------------------------------------------
with right:
    st.markdown("<h3>💬 Chat</h3>", unsafe_allow_html=True)

    # -----------------------------------------------------
    # 1️⃣ FIRST SHOW CHAT HISTORY (TOP)
    # -----------------------------------------------------
    for role, msg in st.session_state.chat_history:
        if role == "user":
            st.markdown(f"<div class='chat-bubble-user'>{msg}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bubble-ai'>{msg}</div>", unsafe_allow_html=True)

    # Space before chat box
    st.markdown("<br><br>", unsafe_allow_html=True)

    # -----------------------------------------------------
    # 2️⃣ THEN CHAT INPUT BOX (BOTTOM)
    # -----------------------------------------------------
    user_msg = st.chat_input("Write your message...")

    if user_msg:
        st.session_state.chat_history.append(("user", user_msg))

        docs = query_chunks(db, user_msg)
        context = build_context(docs)
        answer = reasoning_layer(user_msg, context)

        st.session_state.chat_history.append(("ai", answer))
        st.rerun()
