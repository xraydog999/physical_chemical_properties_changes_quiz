import streamlit as st
import random

st.title("Chemistry Quiz: Physical & Chemical Properties and Changes")
st.write("Answer all 20 questions and submit to see your score!")

# ---------------------------------------
# QUIZ DATA
# ---------------------------------------
questions = [
    {"q": "Which of the following is a *physical property*?",
     "options": ["Flammability", "Density", "Ability to rust", "Reactivity with acid"],
     "answer": "Density"},
    {"q": "Which of the following is a *chemical property*?",
     "options": ["Color", "Melting point", "Toxicity", "Boiling point"],
     "answer": "Toxicity"},
    {"q": "A physical property can be observed:",
     "options": [
         "Only when a new substance forms",
         "Without changing the identity of the substance",
         "Only during a chemical reaction",
         "Only when heat is added"],
     "answer": "Without changing the identity of the substance"},
    {"q": "A chemical property involves:",
     "options": [
         "A change of state only",
         "A change that forms a new substance",
         "A change in shape",
         "A change in mass only"],
     "answer": "A change that forms a new substance"},
    {"q": "Which is a *physical change*?",
     "options": ["Burning wood", "Melting ice", "Rusting iron", "Baking a cake"],
     "answer": "Melting ice"},
    {"q": "Which is a *chemical change*?",
     "options": ["Boiling water", "Dissolving sugar", "Corroding metal", "Breaking glass"],
     "answer": "Corroding metal"},
    {"q": "Electrical conductivity is an example of:",
     "options": ["Physical property", "Chemical property", "Chemical change", "Physical change"],
     "answer": "Physical property"},
    {"q": "Flammability is an example of:",
     "options": ["Physical property", "Chemical property", "Physical change", "Mixture property"],
     "answer": "Chemical property"},
    {"q": "Which of the following signals a *chemical change*?",
     "options": ["A solid forms in solution", "A change in shape", "A change in size", "A change of state"],
     "answer": "A solid forms in solution"},
    {"q": "Which of the following is a *physical property*?",
     "options": ["Reactivity with oxygen", "Hardness", "Ability to burn", "Toxicity"],
     "answer": "Hardness"},
    {"q": "Which of the following is a *chemical change*?",
     "options": ["Cutting aluminum foil", "Boiling alcohol", "Igniting gasoline", "Freezing water"],
     "answer": "Igniting gasoline"},
    {"q": "Malleability refers to:",
     "options": [
         "Ability to be hammered into sheets",
         "Ability to burn",
         "Ability to react with acid",
         "Ability to form a gas"],
     "answer": "Ability to be hammered into sheets"},
    {"q": "Ductility refers to:",
     "options": [
         "Ability to be drawn into wires",
         "Ability to corrode",
         "Ability to ignite",
         "Ability to form a precipitate"],
     "answer": "Ability to be drawn into wires"},
    {"q": "Opening a bottle of soda pop and seeing fizzing occur is:",
     "options": ["Physical change", "Chemical change"],
     "answer": "Physical change"},
    {"q": "Adding vinegar to baking soda and producing gas is:",
     "options": ["Physical change", "Chemical change"],
     "answer": "Chemical change"},
    {"q": "Adding sodium chloride solution to silver nitrate and forming a solid is:",
     "options": ["Physical change", "Chemical change"],
     "answer": "Chemical change"},
    {"q": "Placing magnesium in a flame and producing bright white light and ash is:",
     "options": ["Physical change", "Chemical change"],
     "answer": "Chemical change"},
    {"q": "Boiling point is an example of:",
     "options": ["Chemical property", "Physical property"],
     "answer": "Physical property"},
    {"q": "Rusting occurs because of:",
     "options": ["A physical change", "A chemical property leading to a chemical change"],
     "answer": "A chemical property leading to a chemical change"},
    {"q": "Which of the following best describes a chemical change?",
     "options": [
         "A new substance is formed",
         "The substance changes shape",
         "The substance changes temperature only",
         "The substance changes state only"],
     "answer": "A new substance is formed"}
]

# ---------------------------------------
# RANDOMIZE QUESTIONS ON FIRST LOAD
# ---------------------------------------
if "shuffled_questions" not in st.session_state:
    st.session_state.shuffled_questions = random.sample(questions, len(questions))

# ---------------------------------------
# USER ANSWERS
# ---------------------------------------
user_answers = []

st.subheader("Questions")

for i, q in enumerate(st.session_state.shuffled_questions):
    st.write(f"**{i+1}. {q['q']}**")
    user_choice = st.radio(
        f"Select an answer for Question {i+1}:",
        q["options"],
        key=f"q{i}"
    )
    user_answers.append(user_choice)

    # Progress bar updates as they scroll
    st.progress((i + 1) / len(questions))

# ---------------------------------------
# SUBMIT BUTTON
# ---------------------------------------
if st.button("Submit Quiz"):
    score = 0
    st.subheader("Results")

    for i, q in enumerate(st.session_state.shuffled_questions):
        correct = q["answer"]
        user = user_answers[i]

        if user == correct:
            st.success(f"Question {i+1}: Correct ✔️")
            score += 1
        else:
            st.error(f"Question {i+1}: Incorrect ✘")
            st.write(f"**Correct answer:** {correct}")

    st.write("---")
    st.write(f"### Your final score: **{score} / {len(questions)}**")

    if score == 20:
        st.balloons()
        st.success("Perfect score! Outstanding chemistry mastery!")
    elif score >= 15:
        st.success("Great job! You really understand these concepts.")
    elif score >= 10:
        st.info("Not bad — keep practicing and you'll get even better.")
    else:
        st.warning("Keep studying — you can improve with more practice!")

    # Try Again button
    if st.button("Try Again"):
        st.session_state.clear()
        st.experimental_rerun()
