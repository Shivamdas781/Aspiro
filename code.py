import streamlit as st
# Frontpage
st.set_page_config(
    page_title="Aspiro - Career Guide Chatbot",
    page_icon="🤖",
    layout="wide"
)
# Header
if "messages" not in st.session_state:
    st.session_state.messages = []
st.markdown(
    "<h1 style='text-align: center; color: #3be4faff;'>Aspiro - Career Guide 🤖</h1>", 
    unsafe_allow_html=True
)  
st.markdown(
    """
    <style>
    .stApp {
        background-color: #004D4D;  /*  background */
        color: #;  /*  title */
    }
    .title {
        color: FF3E96;  /* Violet */
        font-size:42px;
        font-weight:bold;
        text-align:center;
    }
    .greeting {
        color: #00cfff;  /* Sky blue */
        font-size:22px;
    }
    .career-title {
        color: #FF8C00;  /* Hot pink */
        font-size:28px;
        font-weight:bold;
    }
    .skills {
        color: #32cd32;  /* Lime green */
        font-size:20px;
    }
    .roadmap {
        color: #f1c40f;  /* Yellow */
        font-size:20px;
    }
    .resources {
        color: #00ffff;  /* Cyan */
        font-size:20px;
    }
    </style>
    """, unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align: center; color: #fdfeffff;'>Your simple career companion for Science, Commerce & Arts 🚀</p>",
    unsafe_allow_html=True
)

#Sidebars
st.sidebar.header("📌 Features")
st.sidebar.markdown("- Chat interface with dynamic responses")
st.sidebar.markdown("- Keyword-based career suggestions")
st.sidebar.markdown("- Trusted resources per career")
st.sidebar.markdown("🔜 Tracking progress (Coming Soon)")

#Intialisation
if "messages" not in st.session_state:
    st.session_state.messages = []

#Career options
career_map = {
    #Science
    "maths": ["Mathematician", "Data Scientist", "AI & ML Engineer"],
    "coding": ["Software Developer", "Full Stack Developer", "Cybersecurity Analyst"],
    "biology": ["Doctor", "Biotechnologist", "Pharmacist"],
    "physics": ["Research Scientist", "Mechanical Engineer","Physics Lecturer"],
    "chemistry": ["Chemical Engineer","Chemistry Lecturer"],
    
    #Commerce
    "commerce": ["Chartered Accountant (CA)", "Financial Analyst", "Economist"],
    "business": ["Entrepreneur", "Management Consultant", "Digital Marketer"],
    
    #Arts
    "arts": ["Psychologist", "Journalist", "Writer"],
    "law": ["Lawyer", "Corporate Legal Advisor"],
    "literature": ["Author", "Content Writer", "Editor"]
}

#RESOURCES
resources = {
    "AI & ML Engineer": ["[Coursera: Machine Learning](https://www.coursera.org/learn/machine-learning)",
                    "[Kaggle Projects](https://www.kaggle.com/)"],
    "Data Scientist":["[Geeks for geeks Data science](https://www.geeksforgeeks.org/data-science/data-science-for-beginners/)",
                    "[NetAcad Data science](https://www.netacad.com/courses/introduction-data-science)"],          
    "Mathematician":["[Stanford university mathematical thinking Course](https://online.stanford.edu/courses/hstar-y0001-introduction-mathematical-thinking)"],
    "Software Developer":["[FreeCodeCamp SDE](https://www.freecodecamp.org/)",
                           "[CS50 Harvard](https://cs50.harvard.edu/x/)"],
    "Full Stack Developer":["[FreeCodeCamp Full stack developer](https://www.freecodecamp.org/learn/full-stack-developer)"],
    "Cybersecurity Analyst":["[Cousera cybersecurity offered by Google](https://grow.google/certificates/cybersecurity/)"],
    "Doctor": ["[NPTEL Biology](https://nptel.ac.in/courses/102)"],
    "Pharmacist": ["[Khan Academy Medicine](https://www.khanacademy.org/science/health-and-medicine)"],
    "Chartered Accountant (CA)": ["[ICAI Official Website](https://www.icai.org/)",
                                  "[CAprep Online](https://www.caprep18.com/)"],
    "Psychologist": ["[Coursera Psychology](https://www.coursera.org/browse/health/psychology)",
                     "[edX Psychology](https://www.edx.org/learn/psychology)"],
    "Chemical Engineer": ["[Coursera Chemistry](https://www.coursera.org/courses?query=chemical%20engineering)",
                     "[edX Psychology](https://www.edx.org/learn/psychology)"],     
    "Mechanical Engineer":["[NPTEL Physics](https://nptel.ac.in/course.html_)"] ,
    "Content Writer":["[Coursera English](https://www.coursera.org/learn/literature)",
                    "[edx English](https://www.edx.org/learn/english-literature)"] ,
    "Lawyer":["[Cousera Introduction to Law](https://www.coursera.org/learn/international-law)",
                    "[Swayam(NLU DELHI)](https://www.classcentral.com/course/swayam-corporate-law-17554)"],
    "Entrepreneur":["[Coursera Entrepreneurship](https://www.coursera.org/learn/consulting-problem-solving)",
                    "[Google Digital Garage-Digital marketing](https://learndigital.withgoogle.com/digitalgarage/course/digital-marketing)"]

}

#Suggesting Carrer option
def suggest_careers(user_input):
    suggestions = []
    for key in career_map:
        if key in user_input.lower():
            suggestions.extend(career_map[key])
    return list(set(suggestions))

# Chating
user_input = st.chat_input("Tell me your interests (e.g., 'I like maths', 'I love coding')")

if user_input:
    #Saving
    st.session_state.messages.append({"role": "user", "content": user_input})

    #suggestion
    careers = suggest_careers(user_input)

    if careers:
        bot_reply = f"✨ Based on your interest, you might explore:\n\n- " + "\n- ".join(careers)
        #Resouces
        bot_reply += "\n\n📚 Recommended Resources:\n"
        for c in careers:
            if c in resources:
                bot_reply += f"\n*{c}*:\n"
                for r in resources[c]:
                    bot_reply += f"- {r}\n"
    else:
        bot_reply = "🤔 I couldn't detect a specific interest. Try keywords like 'maths', 'coding', 'biology', 'commerce',  'arts','etc'."

    # Save bot reply
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

#Outcome
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").markdown(msg["content"], unsafe_allow_html=True)