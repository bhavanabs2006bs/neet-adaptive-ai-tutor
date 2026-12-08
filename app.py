import json
import time
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="NEET Adaptive AI Tutor",
    page_icon="🫀",
    layout="centered",
)

DATA_DIR = Path(__file__).parent / "data"
PROGRESS_FILE = DATA_DIR / "progress.json"

PRECHECK = [
    {
        "id": "heart_pump",
        "topic": "Heart function",
        "question": "What does the heart pump?",
        "options": ["Blood", "Air", "Food", "Water"],
        "answer": "Blood",
        "explanation": (
            "The heart is a muscular organ that pumps blood. "
            "Blood carries oxygen and nutrients around the body."
        ),
    },
    {
        "id": "right_ventricle",
        "topic": "Blood flow",
        "question": "Where does the right ventricle send blood?",
        "options": ["To the lungs", "To the stomach", "To the brain", "To the kidneys"],
        "answer": "To the lungs",
        "explanation": (
            "The right ventricle pumps oxygen-poor blood to the lungs "
            "through the pulmonary artery. In the lungs, blood receives oxygen."
        ),
    },
]

PRACTICE = [
    {
        "question": "Which chamber pumps oxygen-rich blood to the body?",
        "options": ["Right atrium", "Right ventricle", "Left atrium", "Left ventricle"],
        "answer": "Left ventricle",
        "explanation": "The left ventricle pumps oxygen-rich blood into the aorta and onward to the body.",
    },
    {
        "question": "Which blood vessel carries blood from the right ventricle to the lungs?",
        "options": ["Aorta", "Pulmonary artery", "Pulmonary vein", "Vena cava"],
        "answer": "Pulmonary artery",
        "explanation": "The pulmonary artery carries oxygen-poor blood from the right ventricle to the lungs.",
    },
]


def load_progress():
    if not PROGRESS_FILE.exists():
        return {"attempts": 0, "total_correct": 0, "history": []}
    try:
        return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {"attempts": 0, "total_correct": 0, "history": []}


def save_progress(progress):
    DATA_DIR.mkdir(exist_ok=True)
    PROGRESS_FILE.write_text(json.dumps(progress, indent=2), encoding="utf-8")


def init_state():
    defaults = {
        "stage": "precheck",
        "pre_answers": {},
        "pre_times": {},
        "question_started": {},
        "pre_submitted": False,
        "practice_answers": {},
        "practice_times": {},
        "practice_submitted": False,
        "show_explanations": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_session():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    init_state()


init_state()
progress = load_progress()

st.title("🫀 NEET Adaptive AI Tutor")
st.caption("Human Physiology • The heart • Prototype 1.0")
st.write(
    "A small practice tutor that checks what you know, gives a short explanation "
    "when needed, and adapts the next step. Work at your own pace."
)

with st.sidebar:
    st.header("Your learning dashboard")
    st.metric("Completed sessions", progress["attempts"])
    st.metric("Correct answers overall", progress["total_correct"])
    st.divider()
    st.caption("Timing is used only as a gentle learning signal, never as a penalty.")
    if st.button("Start a fresh session", use_container_width=True):
        reset_session()
        st.rerun()

if st.session_state.stage == "precheck":
    st.header("1. Quick knowledge check")
    st.write("Answer these two short questions. There is no countdown.")
    for i, question in enumerate(PRECHECK):
        if i not in st.session_state.question_started:
            st.session_state.question_started[i] = time.monotonic()
        st.subheader(f"Question {i + 1}")
        st.write(question["question"])
        choice = st.radio(
            "Choose one answer:",
            question["options"],
            index=None,
            key=f"pre_{i}",
            label_visibility="collapsed",
        )
        st.session_state.pre_answers[i] = choice
        if choice is not None and i not in st.session_state.pre_times:
            st.session_state.pre_times[i] = round(
                time.monotonic() - st.session_state.question_started[i], 1
            )

    if st.button("Check my answers", type="primary", use_container_width=True):
        if any(st.session_state.pre_answers.get(i) is None for i in range(len(PRECHECK))):
            st.warning("Please answer both questions first.")
        else:
            st.session_state.pre_submitted = True
            st.session_state.stage = "results"
            st.rerun()

elif st.session_state.stage == "results":
    st.header("2. Your learning check")
    score = sum(
        st.session_state.pre_answers[i] == q["answer"]
        for i, q in enumerate(PRECHECK)
    )
    st.metric("Pre-check score", f"{score}/2")

    for i, q in enumerate(PRECHECK):
        correct = st.session_state.pre_answers[i] == q["answer"]
        with st.container(border=True):
            st.write(f"**{q['question']}**")
            st.write(f"Your answer: {st.session_state.pre_answers[i]}")
            if correct:
                st.success("Correct")
            else:
                st.info(f"Correct answer: {q['answer']}")
                st.write(q["explanation"])
            seconds = st.session_state.pre_times.get(i)
            if seconds is not None:
                st.caption(f"Approximate response time: {seconds:.1f} seconds")

    if score == 2:
        st.success("Good foundation! You can move to the practice questions.")
    else:
        st.info(
            "Let's strengthen the concepts you missed. Read the explanations above, "
            "then try two practice questions."
        )

    if st.button("Continue to practice quiz", type="primary", use_container_width=True):
        st.session_state.stage = "practice"
        st.rerun()

elif st.session_state.stage == "practice":
    st.header("3. Short practice quiz")
    st.write("Two questions to reinforce the heart's blood flow.")
    for i, q in enumerate(PRACTICE):
        if f"p{i}" not in st.session_state.question_started:
            st.session_state.question_started[f"p{i}"] = time.monotonic()
        st.subheader(f"Practice question {i + 1}")
        st.write(q["question"])
        choice = st.radio(
            "Choose one answer:",
            q["options"],
            index=None,
            key=f"practice_{i}",
            label_visibility="collapsed",
        )
        st.session_state.practice_answers[i] = choice
        if choice is not None and i not in st.session_state.practice_times:
            st.session_state.practice_times[i] = round(
                time.monotonic() - st.session_state.question_started[f"p{i}"], 1
            )

    if st.button("Submit practice quiz", type="primary", use_container_width=True):
        if any(st.session_state.practice_answers.get(i) is None for i in range(len(PRACTICE))):
            st.warning("Please answer both practice questions first.")
        else:
            st.session_state.practice_submitted = True
            st.session_state.stage = "summary"
            st.rerun()

elif st.session_state.stage == "summary":
    st.header("4. Session summary")
    practice_score = sum(
        st.session_state.practice_answers[i] == q["answer"]
        for i, q in enumerate(PRACTICE)
    )
    pre_score = sum(
        st.session_state.pre_answers[i] == q["answer"]
        for i, q in enumerate(PRECHECK)
    )
    st.metric("Practice score", f"{practice_score}/2")

    for i, q in enumerate(PRACTICE):
        correct = st.session_state.practice_answers[i] == q["answer"]
        with st.container(border=True):
            st.write(f"**{q['question']}**")
            if correct:
                st.success("Correct")
            else:
                st.info(f"Correct answer: {q['answer']}")
            st.write(q["explanation"])
            seconds = st.session_state.practice_times.get(i)
            if seconds is not None:
                st.caption(f"Approximate response time: {seconds:.1f} seconds")

    weak_topics = []
    for i, q in enumerate(PRECHECK):
        if st.session_state.pre_answers[i] != q["answer"]:
            weak_topics.append(q["topic"])

    if weak_topics:
        st.write("**Topics to revisit:** " + ", ".join(weak_topics))
    else:
        st.success("No missed pre-check concepts in this session.")

    # Save one completed session
    if not st.session_state.get("saved", False):
        progress["attempts"] += 1
        progress["total_correct"] += pre_score + practice_score
        progress["history"].append({
            "precheck_score": pre_score,
            "practice_score": practice_score,
            "weak_topics": weak_topics,
            "date": time.strftime("%Y-%m-%d"),
        })
        save_progress(progress)
        st.session_state.saved = True

    st.caption(
        "Timing is approximate and can be affected by reading speed or interruptions. "
        "The app does not label a student as weak based on time alone."
    )
    if st.button("Finish and start again", type="primary", use_container_width=True):
        reset_session()
        st.rerun()

st.divider()
st.caption("Learning prototype only. Check NEET syllabus and trusted textbooks for exam preparation.")
