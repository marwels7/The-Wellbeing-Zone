
import streamlit as st
import random

# --------------------------------
# PAGE SETTINGS
# --------------------------------

st.set_page_config(
    page_title="The Wellbeing Zone",
    page_icon="💚",
    layout="wide"
)

# --------------------------------
# WEBSITE DESIGN
# --------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F5F7FB;
}

/* Main headings */
h1 {
    color: #243B53;
    font-weight: 800;
}

h2, h3 {
    color: #34495E;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E8F0FE;
}

/* Buttons */
.stButton > button {
    background-color: #537FE7;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 22px;
    font-weight: bold;
}

/* Button hover */
.stButton > button:hover {
    background-color: #345FC5;
    color: white;
}

/* Information boxes */
.stAlert {
    border-radius: 12px;
}

/* Cards */
.wellbeing-card {
    background-color: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #E5EAF2;
    min-height: 190px;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# WEBSITE INFORMATION
# --------------------------------

st.sidebar.title("💚 The Wellbeing Zone")
st.sidebar.caption("Learn • Play • Improve")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Home",
        "🥗 Strand 2: Healthy Choices",
        "🧠 Strand 4: Emotional Wellbeing",
        "🎯 Quizzes",
        "🌟 Daily Challenges",
        "🤝 Help & Support"
    ]
)

# --------------------------------
# HOME PAGE
# --------------------------------


if page == "🏠 Home":

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #4169E1, #8B75D7);
        padding: 45px;
        border-radius: 22px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
    ">
        <h1 style="color:white; font-size:42px;">
            Welcome to The Wellbeing Zone 💚
        </h1>
        <p style="font-size:19px;">
            A simple guide to looking after your health and wellbeing.
        </p>
        <p>
            Learn • Explore • Make healthier choices
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.header("Explore Our SPHE Strands")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="wellbeing-card">
            <h2>🥗 Making Healthy Choices</h2>
            <p>
            Discover how everyday decisions affect your
            physical health and lifestyle.
            </p>
            <p>🍎 Nutrition | 🏃 Exercise | 😴 Sleep</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="wellbeing-card">
            <h2>🧠 Emotional Wellbeing</h2>
            <p>
            Understand your emotions, manage stress
            and build positive relationships.
            </p>
            <p>💜 Emotions | 🌱 Confidence | 🤝 Support</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.header("Explore The Website")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🎯 Test Yourself")
        st.write("Challenge yourself with our interactive quizzes.")

    with col2:
        st.markdown("### 🌟 Daily Challenges")
        st.write("Discover positive habits and activities.")

    with col3:
        st.markdown("### 🤝 Get Support")
        st.write("Find helpful information and support organisations.")

    st.divider()

    st.markdown("""
    <div style="text-align:center; padding:20px;">
        Looking after yourself matters.
Make small changes that can improve your wellbeing.
    </div>
    """, unsafe_allow_html=True)



# --------------------------------
# STRAND 2: MAKING HEALTHY CHOICES
# --------------------------------

elif page == "🥗 Strand 2: Healthy Choices":

    st.title("🥗 Making Healthy Choices")

    st.write(
        "Making healthy choices means making decisions "
        "that support your physical health and wellbeing."
    )

    st.divider()

    st.header("1. Healthy Eating")

    st.write(
        "Healthy eating means having a balanced diet that gives "
        "your body the energy and nutrients it needs."
    )

    st.markdown("""
    - Fruit and vegetables provide vitamins and minerals.
    - Protein helps the body grow and repair itself.
    - Carbohydrates provide energy.
    - Calcium helps keep bones and teeth strong.
    - Drinking water helps keep the body hydrated.
    """)


    st.header("2. Physical Activity")

    st.write(
        "Regular physical activity is important for keeping "
        "the body healthy. It can also improve mood and reduce stress."
    )

    st.markdown("""
    - Walking, running and cycling.
    - Playing football or other sports.
    - Dancing and swimming.
    - Exercise can improve fitness and strengthen muscles.
    """)

    st.header("3. Sleep")

    st.write(
        "Getting enough sleep helps with concentration, memory, "
        "mood and everyday energy."
    )

    st.markdown("""
    - Try to keep a regular sleep routine.
    - Reduce screen use before bedtime.
    - Make your bedroom comfortable for sleeping.
    """)

    st.header("4. Alcohol, Smoking and Vaping Awareness")

    st.write(
        "Alcohol, smoking and vaping can have negative effects "
        "on physical health. Learning about their risks helps "
        "young people make informed decisions."
    )

    st.warning(
        "You should never feel pressured into doing something "
        "that could put your health at risk."
    )

    st.header("5. Making Informed Decisions")

    st.write(
        "A healthy choice involves thinking about the possible "
        "consequences of a decision, considering reliable "
        "information and asking for advice when needed."
    )

st.divider()

st.header("Quick Knowledge Check")

st.write("Which of these is an example of a healthy choice?")

answer = st.radio(
    "Choose your answer:",
    [
        "Drinking water throughout the day",
        "Never getting enough sleep",
        "Avoiding all physical activity"
    ]
)

if st.button("Check Answer", key="healthy_choices"):
    if answer == "Drinking water throughout the day":
        st.success("Correct! Drinking water helps keep your body hydrated.")
    else:
        st.error("Not quite! Try again.")


# --------------------------------
# STRAND 4: EMOTIONAL WELLBEING
# --------------------------------

elif page == "🧠 Strand 4: Emotional Wellbeing":

    st.title("🧠 Emotional Wellbeing")

    st.write(
        "Emotional wellbeing is about understanding and managing "
        "your feelings and developing positive relationships."
    )

    st.divider()

    st.header("1. Understanding Emotions")

    st.write(
        "Everyone experiences different emotions. Recognising "
        "how you feel can help you understand what you need."
    )

    st.markdown("""
    - Happiness
    - Sadness
    - Anger
    - Fear
    - Excitement
    - Worry
    """)

    st.header("2. Managing Stress")

    st.write(
        "Stress can happen when we feel under pressure. "
        "There are healthy ways to manage it."
    )

    st.markdown("""
    - Take short breaks when studying.
    - Try slow, steady breathing.
    - Organise schoolwork into smaller tasks.
    - Spend time doing activities you enjoy.
    - Talk to someone you trust.
    """)

    st.header("3. Building Self-Esteem")

    st.write(
        "Self-esteem is how we think and feel about ourselves. "
        "Positive self-esteem can help us feel more confident."
    )

    st.markdown("""
    - Recognise your achievements.
    - Be kind to yourself.
    - Learn from mistakes.
    - Focus on your strengths.
    - Avoid comparing yourself to others.
    """)

    st.header("4. Peer Pressure")

    st.write(
        "Peer pressure happens when people feel influenced "
        "by others to behave in a certain way."
    )

    st.info(
        "You have the right to say no. A good friend should "
        "respect your decisions."
    )

    st.header("5. Healthy Relationships")

    st.write(
        "Healthy relationships are built on respect, trust, "
        "honesty, communication and support."
    )

    st.divider()

    st.header("Quick Knowledge Check")

    st.write("Which of these is a healthy way to manage stress?")

    answer = st.radio(
        "Choose your answer:",
        [
            "Ignoring all your problems",
            "Talking to someone you trust",
            "Avoiding everyone"
        ]
    )

    if st.button("Check Answer", key="emotional_wellbeing"):
        if answer == "Talking to someone you trust":
            st.success("Correct! Talking to someone can help you manage stress.")
        else:
            st.error("Not quite! Try again.")


# --------------------------------
# QUIZZES
# --------------------------------

elif page == "🎯 Quizzes":

    st.title("🎯 Test Your Knowledge!")

    st.write("Choose a quiz and see how much you have learned.")

    quiz_data = {

        "🥗 Healthy Choices Quiz": [
            {
                "question": "1. Which drink is a good choice for staying hydrated?",
                "options": ["Energy drinks", "Water", "Fizzy drinks"],
                "answer": "Water",
                "explanation": "Water helps keep your body hydrated."
            },
            {
                "question": "2. Why is sleep important?",
                "options": [
                    "It helps concentration and memory",
                    "It makes exercise unnecessary",
                    "It replaces healthy eating"
                ],
                "answer": "It helps concentration and memory",
                "explanation": "Sleep supports your brain and body."
            },
            {
                "question": "3. Which is an example of physical activity?",
                "options": ["Watching television", "Walking", "Sleeping"],
                "answer": "Walking",
                "explanation": "Walking is a form of physical activity."
            },
            {
                "question": "4. What should you do if someone pressures you to vape?",
                "options": [
                    "Do it to fit in",
                    "Ignore your own feelings",
                    "Say no and seek support if needed"
                ],
                "answer": "Say no and seek support if needed",
                "explanation": "You should never feel pressured to put your health at risk."
            },
            {
                "question": "5. What is a balanced diet?",
                "options": [
                    "Eating only fruit",
                    "Eating a variety of foods",
                    "Skipping meals"
                ],
                "answer": "Eating a variety of foods",
                "explanation": "A balanced diet includes a variety of foods and nutrients."
            }
        ],

        "🧠 Emotional Wellbeing Quiz": [
            {
                "question": "1. What is self-esteem?",
                "options": [
                    "How you think and feel about yourself",
                    "How many friends you have",
                    "How much money you have"
                ],
                "answer": "How you think and feel about yourself",
                "explanation": "Self-esteem relates to how we value ourselves."
            },
            {
                "question": "2. Which is a healthy way to manage stress?",
                "options": [
                    "Ignoring every problem",
                    "Taking a break and organising your work",
                    "Keeping everything to yourself"
                ],
                "answer": "Taking a break and organising your work",
                "explanation": "Taking breaks and planning tasks can help manage stress."
            },
            {
                "question": "3. What should a good friend show?",
                "options": ["Disrespect", "Honesty and respect", "Pressure"],
                "answer": "Honesty and respect",
                "explanation": "Respect and honesty are important in healthy relationships."
            },
            {
                "question": "4. What is peer pressure?",
                "options": [
                    "Influence from people your age",
                    "Getting enough sleep",
                    "Doing school homework"
                ],
                "answer": "Influence from people your age",
                "explanation": "Peer pressure is influence from others to behave in a certain way."
            },
            {
                "question": "5. Who could you talk to if you were struggling?",
                "options": [
                    "A trusted adult",
                    "Nobody",
                    "Someone who makes you uncomfortable"
                ],
                "answer": "A trusted adult",
                "explanation": "A trusted adult, teacher or school guidance counsellor can offer support."
            }
        ]
    }

    selected_quiz = st.selectbox(
        "Select your quiz:",
        list(quiz_data.keys())
    )

    questions = quiz_data[selected_quiz]

    st.divider()

    st.subheader(selected_quiz)

    with st.form("quiz_form"):

        answers = []

        for i, question in enumerate(questions):

            answer = st.radio(
                question["question"],
                question["options"],
                index=None,
                key=f"{selected_quiz}_{i}"
            )

            answers.append(answer)

        submitted = st.form_submit_button("Submit My Answers")

    if submitted:

        if None in answers:

            st.warning("Please answer all five questions before submitting.")

        else:

            score = 0

            for i, question in enumerate(questions):

                if answers[i] == question["answer"]:
                    score += 1

            st.session_state["quiz_result"] = {
                "quiz": selected_quiz,
                "score": score
            }

    if "quiz_result" in st.session_state:

        result = st.session_state["quiz_result"]

        if result["quiz"] == selected_quiz:

            st.divider()

            st.header("Your Results")

            score = result["score"]

            st.metric("Your Score", f"{score}/5")

            st.progress(score / 5)

            if score == 5:
                st.success("Excellent! You got every question correct!")

            elif score >= 3:
                st.info("Well done! You have a good understanding of this topic.")

            else:
                st.warning("Good effort! Read the information again and try once more.")

            st.write("### Review Your Answers")

            for i, question in enumerate(questions):
                st.write(question["question"])

                if answers[i] == question["answer"]:
                    st.success("Correct!")
                else:
                    st.error("Incorrect. The correct answer is: " + question["answer"])

                st.caption(question["explanation"])


# --------------------------------
# DAILY CHALLENGES
# --------------------------------

elif page == "🌟 Daily Challenges":

    st.title("🌟 Daily Wellbeing Challenges")

    st.write(
        "Try these positive activities to support your everyday wellbeing."
    )

    challenges = [
        "Drink water throughout the day.",
        "Spend some time being physically active.",
        "Take a break from your screens.",
        "Get some fresh air.",
        "Talk to a friend or trusted person."
    ]

    st.divider()

    st.header("Your Daily Checklist")
    st.info(
        "Tip: You don't have to complete every challenge. "
        "Even one small positive action can help your wellbeing."
    )

    completed = 0

    for i, challenge in enumerate(challenges):

        if st.checkbox(challenge, key=f"habit_{i}"):
            completed += 1

    st.divider()

    st.subheader("Your Progress")

    st.progress(completed / len(challenges))

    st.write(f"You completed {completed} out of 5 challenges!")

    if completed == 5:
        st.success("Amazing! You completed all five challenges!")

    elif completed > 0:
        st.info("Great progress! Every positive habit counts.")

    else:
        st.write("Start with one small challenge today!")

    st.divider()

    st.header("💬 Positive Affirmation Generator")

    affirmations = [
        "I am capable of achieving my goals.",
        "My feelings matter.",
        "I can learn from my mistakes.",
        "I deserve respect and kindness.",
        "I can take things one step at a time.",
        "I am allowed to ask for help."
    ]

    if "affirmation" not in st.session_state:
        st.session_state["affirmation"] = "Click below for a positive message!"

    st.info(st.session_state["affirmation"])

    if st.button("Generate a Positive Message"):

        st.session_state["affirmation"] = random.choice(affirmations)

        st.rerun()


# --------------------------------
# HELP AND SUPPORT
# --------------------------------

elif page == "🤝 Help & Support":

    st.title("🤝 Help & Support")

    st.write(
        "Sometimes everyone needs a little support. "
        "It is important to know that you do not have to "
        "deal with difficult situations alone."
    )

    st.divider()

    st.header("Who can you talk to?")

    st.markdown("""
    - A parent or guardian.
    - A trusted family member.
    - A teacher.
    - Your school guidance counsellor.
    - Your GP.
    """)

    st.header("Useful Irish Organisations")

    st.subheader("🟢 Jigsaw")

    st.write(
        "Jigsaw provides mental health support and information "
        "for young people in Ireland."
    )

    st.link_button(
        "Visit Jigsaw",
        "https://jigsaw.ie/"
    )

    st.divider()

    st.subheader("🟢 SpunOut")

    st.write(
        "SpunOut provides information and advice on health, "
        "wellbeing and everyday issues affecting young people."
    )

    st.link_button(
        "Visit SpunOut",
        "https://spunout.ie/"
    )

    st.divider()

    st.subheader("🟢 HSE")

    st.write(
        "The HSE provides information about physical and "
        "mental health services in Ireland."
    )

    st.link_button(
        "Visit the HSE",
        "https://www2.hse.ie/"
    )

    st.divider()

    st.success(
        "Asking for help is a positive step. "
        "You deserve to feel safe, supported and respected."
    )


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "© The Wellbeing Zone | SPHE CBA | "
    "Making Healthy Choices & Emotional Wellbeing"
)

