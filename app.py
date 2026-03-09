import streamlit as st
from sentence_transformers import SentenceTransformer, util


# -----------------------------
# Load embedding model
# -----------------------------

@st.cache_resource
def load_model():
    return SentenceTransformer("all-mpnet-base-v2")


model = load_model()

# -----------------------------
# Load dataset
# -----------------------------

questions = []
answers = []

with open("questions.txt", "r", encoding="utf-8") as f:

    for line in f:

        if "|" not in line:
            continue

        q, a = line.strip().split("|", 1)

        questions.append(q)
        answers.append(a)

# create embeddings for ideal answers
answer_embeddings = model.encode(answers, convert_to_tensor=True)

# -----------------------------
# Streamlit UI
# -----------------------------

st.title("AI Interview Answer Evaluator")

st.write("Practice interview questions and get instant feedback on your answers.")

# choose question
selected_question = st.selectbox("Select a question", questions)

# user answer
user_answer = st.text_area("Write your answer")

# -----------------------------
# Evaluate Answer
# -----------------------------

if st.button("Evaluate Answer"):

    if user_answer.strip() == "":
        st.warning("Please enter your answer.")

    else:

        # convert user answer to embedding
        user_embedding = model.encode(user_answer, convert_to_tensor=True)

        # get index of question
        idx = questions.index(selected_question)

        # similarity
        similarity = util.cos_sim(user_embedding, answer_embeddings[idx])

        score = float(similarity[0][0]) * 100

        st.subheader("Evaluation Result")

        st.write("Similarity Score:", round(score, 2), "%")

        # feedback
        if score > 85:
            st.success("Excellent answer! Very close to the ideal answer.")

        elif score > 70:
            st.info("Good answer, but you could add more details.")

        elif score > 50:
            st.warning("Average answer. Try including more key concepts.")

        else:
            st.error("Weak answer. Review the concept and try again.")

        # show ideal answer
        st.subheader("Ideal Answer")

        st.write(answers[idx])