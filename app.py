import streamlit as st
from rag import generate_answer
from knowledge_base import KNOWLEDGE_BASE


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Campus Copilot",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded",
)


# -----------------------------
# Minimal, intentional styling
# -----------------------------

st.markdown(
    """
    <style>
        #MainMenu, footer {visibility: hidden;}

        html, body, [class*="css"] {
            font-family: "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
        }

        .block-container {
            padding-top: 2rem;
            max-width: 760px;
        }

        /* Header */
        .cc-header {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            margin-bottom: 0.1rem;
        }
        .cc-header h1 {
            font-size: 1.6rem;
            font-weight: 700;
            margin: 0;
            letter-spacing: -0.01em;
        }
        .cc-subtitle {
            color: #8a8f98;
            font-size: 0.92rem;
            margin-top: 0.15rem;
            margin-bottom: 1.4rem;
        }

        /* Chat bubbles */
        [data-testid="stChatMessage"] {
            padding: 0.9rem 1.1rem;
            border-radius: 14px;
            margin-bottom: 0.6rem;
            border: 1px solid rgba(128,128,128,0.15);
        }

        /* Category pill buttons in sidebar */
        div.stButton > button {
            width: 100%;
            border-radius: 10px;
            border: 1px solid rgba(128,128,128,0.25);
            text-align: left;
            padding: 0.5rem 0.8rem;
            font-size: 0.85rem;
            background: transparent;
        }
        div.stButton > button:hover {
            border-color: #6c5ce7;
            color: #6c5ce7;
        }

        .cc-badge {
            display: inline-block;
            font-size: 0.72rem;
            padding: 0.15rem 0.55rem;
            border-radius: 999px;
            background: rgba(108, 92, 231, 0.12);
            color: #6c5ce7;
            margin-right: 0.3rem;
            margin-bottom: 0.3rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------
# Session State
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

CATEGORIES = sorted({doc["category"] for doc in KNOWLEDGE_BASE})

QUICK_QUESTIONS = [
    "What is the minimum attendance required?",
    "How do scholarships work here?",
    "What happens if I'm caught with unfair means in an exam?",
    "Can I change my hostel room mid-semester?",
]


# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:
    st.markdown("### 🎓 Campus Copilot")
    st.caption("A local, retrieval-based support assistant.")

    st.markdown("---")
    st.markdown("**Topics covered**")
    for cat in CATEGORIES:
        st.markdown(f'<span class="cc-badge">{cat}</span>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Quick questions**")
    for q in QUICK_QUESTIONS:
        if st.button(q, key=f"quick_{q}"):
            st.session_state["pending_question"] = q

    st.markdown("---")
    if st.session_state.messages:
        st.caption(f"{len(st.session_state.messages)} messages in this session")
    if st.button("🗑️ Clear conversation"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.caption(
        "Runs fully locally: TF-IDF retrieval over a small knowledge base, "
        "no external API calls."
    )


# -----------------------------
# Header
# -----------------------------

st.markdown(
    '<div class="cc-header"><h1>Campus Copilot</h1></div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="cc-subtitle">Ask about academic rules, attendance, exams, '
    'scholarships, or student services.</div>',
    unsafe_allow_html=True,
)


# -----------------------------
# Welcome Message
# -----------------------------

if not st.session_state.messages:
    with st.chat_message("assistant", avatar="🎓"):
        st.markdown(
            "Hey! I can help you find information about:\n\n"
            "- 📚 Academic rules\n"
            "- 📊 Attendance\n"
            "- 📝 Examinations\n"
            "- 🎓 Scholarships\n"
            "- 🏢 Student services\n\n"
            "Ask a question, or try one of the quick questions in the sidebar."
        )


# -----------------------------
# Display Previous Messages
# -----------------------------

for message in st.session_state.messages:
    avatar = "🎓" if message["role"] == "assistant" else "🧑‍🎓"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander(f"📚 Sources ({len(message['sources'])})"):
                for source in message["sources"]:
                    st.write(f"- {source}")


# -----------------------------
# Chat Input (typed or sidebar quick-question)
# -----------------------------

question = st.chat_input("Ask a student support question...")

if not question and "pending_question" in st.session_state:
    question = st.session_state.pop("pending_question")


# -----------------------------
# Process Question
# -----------------------------

if question:

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user", avatar="🧑‍🎓"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="🎓"):
        with st.spinner("Searching knowledge base..."):
            try:
                answer, retrieved = generate_answer(question)

                sources = list(dict.fromkeys(item["source"] for item in retrieved))

                st.markdown(answer)

                if sources:
                    with st.expander(f"📚 Sources ({len(sources)})"):
                        for source in sources:
                            st.write(f"- {source}")

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "sources": sources,
                    }
                )

            except Exception:
                st.error(
                    "Sorry, something went wrong while processing your question."
                )
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": "An error occurred while processing your question.",
                    }
                )
