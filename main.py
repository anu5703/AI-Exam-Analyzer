import streamlit as st
from data.topics import TOPICS
from quiz.generator import generate_quiz
from evaluation.scorer import calculate_score
from evaluation.analyzer import get_weak_areas
from llm.feedback import generate_feedback
from utils.session import init_session

st.set_page_config(page_title="AI Exam Analyzer")

init_session()

st.title("AI Exam Performance Analyzer")

# Topic Selection
if not st.session_state.quiz_started:
    topic = st.selectbox(
        "Choose a topic",
        ["-- Select a Topic --"] + TOPICS
    )
else:
    topic = st.session_state.selected_topic
    st.selectbox("Chosen Topic", [topic], disabled=True)

# Start Quiz
if st.button("Start Quiz"):

    if topic == "-- Select a Topic --":
        st.warning("Please select a topic first")
    else:
        st.session_state.quiz_started = True
        st.session_state.selected_topic = topic
        st.session_state.quiz = generate_quiz(topic)
        st.session_state.answers = {}
        st.session_state.submitted = False
        st.rerun()

# Quiz UI
if st.session_state.quiz_started:

    quiz = st.session_state.quiz
    topic = st.session_state.selected_topic

    st.write(f"### Topic: {topic}")

    all_answered = True

    for i, q in enumerate(quiz):
        st.subheader(f"Q{i+1}: {q['question']}")

        choice = st.radio(
            "Select an answer",
            q["options"],
            index=None,
            key=f"q_{i}",
            disabled=st.session_state.submitted
        )

        st.session_state.answers[i] = choice

        if choice is None:
            all_answered = False

        # Inline Feedback AFTER submission
        if st.session_state.submitted:
            correct = q["answer"]

            if choice == correct:
                st.success("✅ Correct — Good understanding")
            else:
                st.error("❌ Incorrect — Needs improvement")
                st.info(f"💡 Correct Answer: {correct}")
                st.markdown(f"**Correct Answer:** {correct}")

        else:
            if choice is None:
                st.caption("⚠️ Not answered")

        st.write("---")

    # Submit Button
    if not st.session_state.submitted:
        if st.button("Submit Quiz"):

            if not all_answered:
                st.warning("Please answer all questions before submitting.")
            else:
                st.session_state.submitted = True
                st.rerun()

# Results Section
if st.session_state.submitted:

    quiz = st.session_state.quiz
    answers = st.session_state.answers
    topic = st.session_state.selected_topic

    score = calculate_score(quiz, answers)
    analysis = get_weak_areas(quiz, answers)

    st.success(f"Score: {score}/{len(quiz)}")
    accuracy = (score / len(quiz)) * 100

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Score", f"{score}/{len(quiz)}")

    with col2:
        st.metric("Accuracy", f"{accuracy:.1f}%")

    st.divider()

    # Performance Breakdown
    st.subheader("📉 Performance Breakdown")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Weak Topics")
        if analysis["topic_errors"]:
            for k, v in analysis["topic_errors"].items():
                st.markdown(f"- **{k}** → {v} mistakes")
        else:
            st.markdown("No major topic weaknesses 🎉")

    with col2:
        st.markdown("### Difficulty Analysis")
        if analysis["difficulty_errors"]:
            for k, v in analysis["difficulty_errors"].items():
                st.markdown(f"- **{k}** → {v} mistakes")
        else:
            st.markdown("Balanced performance ✅")

    st.divider()

    # Study Plan
    st.subheader("🧠 Personalized Study Plan")

    with st.spinner("Generating AI study plan..."):
        feedback = generate_feedback(
            score,
            len(quiz),
            analysis,
            topic,
            quiz,
            answers
        )

    with st.expander("📘 View Your Personalized Study Plan", expanded=True):
        st.markdown(feedback)