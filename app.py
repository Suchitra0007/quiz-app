import streamlit as st
import requests

# Backend URL
BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Quiz App", layout="centered")

st.title("🧠 AI Quiz Application")
st.write("Generate quizzes using AI and submit your answers")

# ---------------------------
# QUIZ GENERATION
# ---------------------------
st.header("📌 Generate Quiz")

language = st.selectbox("Select Language", ["Python", "Java", "C++", "JavaScript"])
difficulty = st.selectbox("Select Difficulty", ["easy", "medium", "hard"])
num_questions = st.slider("Number of Questions", 1, 10, 3)

if st.button("🚀 Generate Quiz"):
    payload = {
        "language": language,
        "difficulty": difficulty,
        "num_questions": num_questions
    }

    try:
        response = requests.post(f"{BACKEND_URL}/quiz/generate", json=payload)

        if response.status_code == 200:
            st.session_state.questions = response.json()
            st.success("Quiz generated successfully!")
        else:
            st.error("Failed to generate quiz")

    except Exception as e:
        st.error(str(e))

# ---------------------------
# SHOW QUESTIONS
# ---------------------------
if "questions" in st.session_state:
    st.header("📝 Answer the Quiz")

    user_answers = []

    for q in st.session_state.questions:
        st.subheader(f"Q{q['id']}: {q['question']}")
        option = st.radio(
            f"Select answer for Q{q['id']}",
            q["options"],
            key=q["id"]
        )

        user_answers.append({
            "question_id": q["id"],
            "selected_option": option
        })

    # ---------------------------
    # SUBMIT QUIZ
    # ---------------------------
    if st.button("✅ Submit Quiz"):
        submission_payload = {
            "answers": user_answers
        }

        try:
            submit_response = requests.post(
                f"{BACKEND_URL}/quiz/submit",
                json=submission_payload
            )

            if submit_response.status_code == 200:
                result = submit_response.json()
                st.success("Quiz submitted successfully!")
                st.json(result)
            else:
                st.error("Error submitting quiz")

        except Exception as e:
            st.error(str(e))