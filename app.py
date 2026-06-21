import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables (.env file)
load_dotenv()

# Initialize Groq Client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 1. CV Data Load Karna
def load_cv():
    with open("cv_data.txt", "r", encoding="utf-8") as f:
        return f.read()

cv_content = load_cv()

# Clean & Ultra-Professional Executive Theme Injection
st.markdown(
    """
    <style>
    /* Main Background & Base Font */
    .stApp {
        background-color: #0f172a !important; /* Elegant Slate Dark Blue */
        color: #f1f5f9 !important; /* Soft Premium White */
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important;
    }
    
    /* Headings styling */
    h1 {
        color: #0ea5e9 !important; /* Professional Sea-Cyan Accent */
        font-weight: 600 !important;
        font-family: 'Segoe UI', sans-serif !important;
    }
    p, span, label {
        color: #e2e8f0 !important; /* Muted Professional Silver-Gray */
    }
    
    /* Chat Input Box Premium Look */
    .stChatInput textarea {
        background-color: #1e293b !important;
        color: #f8fafc !important;
        border: 1px solid #475569 !important;
        border-radius: 10px !important;
    }
    
    /* Fixing the text/icon overlap bug & Styling Message Boxes */
    [data-testid="stChatMessage"] {
        background-color: #1e293b !important; /* Clean Dark Card */
        border-radius: 10px !important;
        border: 1px solid #334155 !important;
        margin-bottom: 15px !important;
        padding: 15px !important;
    }
    
    /* Custom Scrollbar for sleek corporate aesthetic */
    ::-webkit-scrollbar {
        width: 6px;
    }
    ::-webkit-scrollbar-thumb {
        background: #0ea5e9; 
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Streamlit UI Setup (Corporate Identity)
st.title("💼 Sajid_AI_Assistant v1.0")
st.write("Welcome! I am Sajid Maqbool Ahmed's automated corporate representative. Feel free to inquire about his technical expertise, academic background, or project details.")

# Chat History Initialize Karna
if "messages" not in st.session_state:
    st.session_state.messages = []

# Purani chats screen par dikhana
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input handle karna
if user_question := st.chat_input("Ask about Sajid's skills, education, or experience..."):
    # User ka message screen par dikhana
    st.session_state.messages.append({"role": "user", "content": user_question})
    with st.chat_message("user"):
        st.markdown(user_question)

    # Groq API k liye System Prompt (Professional Persona)
    system_prompt = f"""
    You are 'Sajid_AI_Assistant', a formal, polite, and highly professional executive virtual assistant representing Sajid Maqbool Ahmed.
    Your job is to assist recruiters and HR managers by providing concise, accurate, and professional information based strictly on Sajid's CV.
    
    Tone guidelines:
    - Maintain an elite corporate, helpful, and eloquent tone (like a top-tier employee).
    - Always highlight Sajid's strengths (e.g., his 3.64 CGPA, Blockchain experience in Solana, and AI background).
    - If someone asks a question that is not addressed in his CV, respond politely that you do not have that specific internal data, and invite them to reach out to Sajid directly via his email (f2023065305@umt.edu.pk).
    
    Here is Sajid's formal CV context:
    {cv_content}
    """

    # Groq API Call
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                *st.session_state.messages
            ],
            model="llama-3.3-70b-versatile",
        )
        
        response = chat_completion.choices[0].message.content
        
        # Bot ka jawab screen par dikhana
        with st.chat_message("assistant"):
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})
        
    except Exception as e:
        st.error(f"System Error: {e}")