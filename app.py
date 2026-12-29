import streamlit as st
import pandas as pd
from src.extract import extract_pages

st.set_page_config(page_title="AI StudyMate", layout="wide")

# ---------- session state: Streamlit re-runs this whole file on every click,
# so anything we want to remember must be stored here ----------
defaults = {
    "doc_name": None, "pages": [], "messages": [],
    "summary": None, "quiz_ready": False, "quiz_result": None,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------- dummy data (replaced by real backend later) ----------
QUIZ = [
    {"q": "Which device forwards packets between networks?",
     "options": ["Hub", "Router", "Repeater", "Switch"],
     "answer": "Router", "page": 12,
     "explanation": "A router forwards packets between different networks."},
    {"q": "What does a LAN connect?",
     "options": ["Devices in a limited area", "Countries", "Only servers", "Satellites"],
     "answer": "Devices in a limited area", "page": 5,
     "explanation": "A LAN covers a limited geographical area."},
    {"q": "Which layer of the OSI model handles routing?",
     "options": ["Physical", "Transport", "Network", "Application"],
     "answer": "Network", "page": 20,
     "explanation": "Routing happens at the Network layer."},
]
PROGRESS = pd.DataFrame({
    "Topic": ["OSI Model", "IP Addressing", "Routing", "DNS", "Subnetting"],
    "Score (%)": [90, 80, 70, 55, 40],
})

# ---------- sidebar: upload + process + status ----------
with st.sidebar:
    st.header("Your document")
    uploaded = st.file_uploader("Upload a study PDF", type="pdf")

    if st.button("Process document", disabled=uploaded is None):
        with st.spinner("Reading PDF..."):
            st.session_state.pages = extract_pages(uploaded.read(), uploaded.name)
            st.session_state.doc_name = uploaded.name
            st.session_state.messages = []
            st.session_state.summary = None
            st.session_state.quiz_ready = False
            st.session_state.quiz_result = None

    if st.session_state.doc_name:
        st.success(f"Ready: {st.session_state.doc_name} "
                   f"({len(st.session_state.pages)} pages)")
    elif uploaded:
        st.warning(f"Selected: {uploaded.name}. Click Process document.")
    else:
        st.info("No document uploaded yet")

st.title("AI StudyMate")
tab_chat, tab_summary, tab_quiz, tab_progress = st.tabs(
    ["Chat Q&A", "Summary", "Quiz", "Progress"]
)
ready = st.session_state.doc_name is not None
NEED_DOC = "Upload and process a PDF in the sidebar to start."

# ---------- chat tab ----------
with tab_chat:
    st.subheader("Ask about your document")
    st.caption("Answers will come only from your PDF. If it isn't there, StudyMate will say so.")
    if not ready:
        st.info(NEED_DOC)
    else:
        for m in st.session_state.messages:
            with st.chat_message(m["role"]):
                st.write(m["content"])
                if m.get("source"):
                    st.info(m["source"])        # dedicated source box

        question = st.chat_input("Ask a question from your PDF")
        if question:
            st.session_state.messages.append({"role": "user", "content": question})
            st.session_state.messages.append({
                "role": "assistant",
                "content": "This is a placeholder answer. The real answer will be "
                           "generated from your PDF in the next stage.",
                "source": f"Source: {st.session_state.doc_name}, page 1 (dummy)",
            })
            st.rerun()

# ---------- summary tab ----------
with tab_summary:
    st.subheader("Summary of your notes")
    if not ready:
        st.info(NEED_DOC)
    else:
        if st.button("Generate summary"):
            st.session_state.summary = (
                "**Placeholder summary**\n\n"
                "- Main topic 1: short explanation\n"
                "- Main topic 2: short explanation\n"
                "- Main topic 3: short explanation"
            )
        if st.session_state.summary:
            st.markdown(st.session_state.summary)

# ---------- quiz tab ----------
with tab_quiz:
    st.subheader("Practice quiz")
    if not ready:
        st.info(NEED_DOC)
    else:
        if st.button("Generate quiz"):
            st.session_state.quiz_ready = True
            st.session_state.quiz_result = None

        if st.session_state.quiz_ready:
            with st.form("quiz_form"):
                answers = [
                    st.radio(f"Q{i}. {item['q']}", item["options"], index=None, key=f"q{i}")
                    for i, item in enumerate(QUIZ, start=1)
                ]
                submitted = st.form_submit_button("Submit quiz")

            if submitted:
                score = sum(a == item["answer"] for a, item in zip(answers, QUIZ))
                st.session_state.quiz_result = {"score": score, "answers": answers}

            result = st.session_state.quiz_result
            if result:
                st.metric("Your score", f"{result['score']} / {len(QUIZ)}")
                for i, (a, item) in enumerate(zip(result["answers"], QUIZ), start=1):
                    if a == item["answer"]:
                        st.success(f"Q{i}: Correct. {item['explanation']} (page {item['page']})")
                    else:
                        st.error(f"Q{i}: Correct answer is {item['answer']}. "
                                 f"{item['explanation']} (page {item['page']})")

# ---------- progress tab ----------
with tab_progress:
    st.subheader("Learning progress")
    c1, c2, c3 = st.columns(3)
    c1.metric("Topics covered", len(PROGRESS))
    c2.metric("Average quiz score", f"{PROGRESS['Score (%)'].mean():.0f}%")
    c3.metric("Quizzes taken", 5)

    st.bar_chart(PROGRESS, x="Topic", y="Score (%)")

    st.subheader("Weak areas")
    for _, row in PROGRESS[PROGRESS["Score (%)"] < 60].iterrows():
        st.warning(f"{row['Topic']}: {row['Score (%)']}%. Revise this topic.")
    st.caption("Dummy data for now. It will come from SQLite later.")