import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="The 3% Proposal",
    page_icon=None,
    layout="wide"
)

st.markdown("""
<style>
    [data-testid="stAppViewContainer"] {
        background-color: #0b0f17;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1150px;
    }

    .hero {
        padding: 42px;
        border-radius: 24px;
        background: linear-gradient(135deg, #111827, #1f2937);
        color: white;
        margin-bottom: 28px;
        box-shadow: 0 18px 40px rgba(0,0,0,0.18);
    }

    .hero h1 {
        font-size: 3rem;
        margin-bottom: 0.4rem;
        letter-spacing: -1px;
        color: white;
    }

    .hero p {
        font-size: 1.15rem;
        color: #e5e7eb;
        max-width: 780px;
        line-height: 1.6;
    }

    .hero .small-label {
        color: #cbd5e1;
    }

    .card {
        padding: 24px;
        border-radius: 20px;
        background: #ffffff;
        color: #111827;
        border: 1px solid #e5e7eb;
        box-shadow: 0 8px 24px rgba(0,0,0,0.08);
        margin-bottom: 18px;
    }

    .card h2,
    .card h3,
    .card p {
        color: #111827;
    }

    .small-label {
        color: #4b5563;
        text-transform: uppercase;
        font-size: 0.75rem;
        letter-spacing: 0.08em;
        font-weight: 700;
        margin-bottom: 6px;
    }

    .quote {
        border-left: 5px solid #111827;
        padding-left: 18px;
        color: #1f2937;
        font-size: 1.05rem;
        line-height: 1.6;
    }

    .contract {
        background: #eaf2ff;
        color: #0f172a;
        border: 1px dashed #3b82f6;
        padding: 22px;
        border-radius: 18px;
        line-height: 1.7;
    }

    .contract strong,
    .contract li,
    .contract p {
        color: #0f172a;
    }

    .footer-note {
        color: #9ca3af;
        font-size: 0.9rem;
        text-align: center;
        margin-top: 32px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="small-label">Independence High School CSA</div>
    <h1>The 3% Proposal</h1>
    <p>
        Hi Mr. Pollack, I hope this will allow you to consider me for a small bit of extra credit that would really help out my grade and goal to go to UVA.
    </p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.2, 0.8])

with left:
    st.markdown("""
    <div class="card">
        <div class="small-label">Opening Statement</div>
        <h2>Dear Mr. Pollack,</h2>
        <p class="quote">
            I am requesting the chance to earn up to 3% extra credit in CSA by showing my understanding (even though this is python).
        </p>
    </div>
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="card">
        <div class="small-label">The Ask</div>
        <h2>3%</h2>
        <p>
           Not automatically given extra credit..
        </p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("Why this deserves consideration")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <div class="small-label">Reason 1</div>
        <h3>It demonstrates initiative</h3>
        <p>
            Hopefully this shows willingness to go above and beyond, take ownership of my learning, and put in extra effort to improve.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <div class="small-label">Reason 2</div>
        <h3>It uses real CS thinking</h3>
        <p>
            This project includes variables, user input, conditionals, functions,
            layout design, data visualization. 
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <div class="small-label">Reason 3</div>
        <h3>It can be graded fairly</h3>
        <p>
            I really need this grade though.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.subheader("3% impact simulator")

st.write("This section shows that the request is reasonable.")

current_grade = st.slider("Current grade", min_value=0.0, max_value=100.0, value=87.0, step=0.1)
extra_credit = st.slider("Requested extra credit", min_value=0.0, max_value=5.0, value=3.0, step=0.1)

new_grade = min(100, current_grade + extra_credit)

a, b, c = st.columns(3)

with a:
    st.metric("Current grade", f"{current_grade:.1f}%")

with b:
    st.metric("With extra credit", f"{new_grade:.1f}%", delta=f"+{extra_credit:.1f}%")

with c:
    if new_grade >= 90:
        message = "A-range reached"
    elif new_grade >= 80:
        message = "B-range secured"
    elif new_grade >= 70:
        message = "Passing range strengthened"
    else:
        message = "Still needs work"
    st.metric("Result", message)

chart_data = pd.DataFrame(
    {
        "Grade": [current_grade, new_grade]
    },
    index=["Before proposal", "After earned extra credit"]
)

st.bar_chart(chart_data)

st.divider()

st.subheader("Proposed extra credit contract")

st.markdown("""
<div class="contract">
    <strong>I am not asking for free points (well I kind of am but).</strong><br><br>

    I am proposing that Mr. Pollack allow me to earn up to 3% extra credit by completing
    a CSA-related extension project with requirements.

    <br><br>

    <strong>Possible deliverables:</strong>
    <ul>
        <li>Build and submit this Streamlit website.</li>
        <li>Add one Java-based CSA concept explanation, such as inheritance, arrays, ArrayLists, or recursion.</li>
        <li>Create a short reflection explaining what I learned and what I improved.</li>
        <li>Submit clean code with comments and a readable structure.</li>
        <li>Accept that the final extra credit amount is up to Mr. Pollack's judgment.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.subheader("CSA concept proof")

concept = st.selectbox(
    "Choose a concept to explain",
    ["Arrays", "ArrayLists", "Inheritance", "Recursion", "Boolean logic"]
)

if concept == "Arrays":
    st.code("""
int[] scores = {88, 92, 79, 95};

int total = 0;
for (int score : scores) {
    total += score;
}

double average = (double) total / scores.length;
System.out.println(average);
""", language="java")
    st.write("Arrays store multiple values of the same type. This example loops through scores and calculates an average.")

elif concept == "ArrayLists":
    st.code("""
ArrayList<String> topics = new ArrayList<String>();

topics.add("Loops");
topics.add("Classes");
topics.add("Inheritance");

for (String topic : topics) {
    System.out.println(topic);
}
""", language="java")
    st.write("ArrayLists are flexible lists that can grow or shrink while the program runs.")

elif concept == "Inheritance":
    st.code("""
public class Student {
    public void study() {
        System.out.println("Studying...");
    }
}

public class CSAStudent extends Student {
    public void code() {
        System.out.println("Writing Java...");
    }
}
""", language="java")
    st.write("Inheritance lets one class reuse behavior from another class while adding its own features.")

elif concept == "Recursion":
    st.code("""
public static int factorial(int n) {
    if (n == 0) {
        return 1;
    }
    return n * factorial(n - 1);
}
""", language="java")
    st.write("Recursion happens when a method calls itself. A base case stops it from running forever.")

else:
    st.code("""
boolean studied = true;
boolean projectSubmitted = true;

if (studied && projectSubmitted) {
    System.out.println("Extra credit request has evidence.");
}
""", language="java")
    st.write("Boolean logic helps programs make decisions using true and false conditions.")

st.divider()

st.subheader("Final message generator (not supposed to have my name)")

student_name = st.text_input("Your name", value="Your student")
project_name = st.text_input("Project name", value="The 3% Proposal Website")

final_message = f"""
Dear Mr. Pollack,

I made {project_name} as a serious extra credit proposal for CSA.

I am asking for the opportunity to earn up to 3% extra credit by completing work that shows effort,
improvement, and understanding of computer science. I understand that this should be earned, not given,
and I am willing to complete any reasonable requirements you think are fair.

Thank you for considering my request.

Sincerely,
{student_name}
"""

st.text_area("Copy this message into an email or submit it with the project:", final_message, height=260)

st.divider()

st.markdown("""
<div class="card">
    <div class="small-label">Closing Argument</div>
    <h2>The grade boost is really needed</h2>
    <p>
        A 3% extra credit opportunity would reward would reinforce CSA learning
        and give me a chance to show improvement through a project.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    f"<div class='footer-note'>Built with Streamlit .</div>",
    unsafe_allow_html=True
)