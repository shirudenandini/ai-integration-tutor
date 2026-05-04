import streamlit as st

# Page config
st.set_page_config(page_title="Integration Tutor", page_icon="📘", layout="centered")

# Title
st.title("📘 Integration Tutor")
st.caption("Learn integration in different styles")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mode selection
mode = st.selectbox(
    "Choose Learning Mode",
    ["Step-by-Step", "Hint", "Beginner", "Exam"]
)

# Input
user_input = st.text_input("Enter your question (e.g., x^2, sin(x), e^x):")

# Logic
def get_response(mode, question):
    q = question.lower()

    if "x^2" in q:
        if mode == "Step-by-Step":
            return """Step 1: Use power rule  
Step 2: Increase power → x³  
Step 3: Divide by new power  

Final Answer: x³/3 + C"""

        elif mode == "Hint":
            return "Hint: Increase the power by 1 and divide by the new power."

        elif mode == "Beginner":
            return "Integration is the reverse of differentiation. For x², increase power to 3 and divide by 3."

        elif mode == "Exam":
            return "Formula: ∫ xⁿ dx = xⁿ⁺¹/(n+1) + C\nAnswer: x³/3 + C"

    elif "sin" in q:
        return "∫ sin(x) dx = -cos(x) + C"

    elif "cos" in q:
        return "∫ cos(x) dx = sin(x) + C"

    elif "e^x" in q or "exp" in q:
        return "∫ e^x dx = e^x + C"

    elif "1/x" in q or "ln" in q:
        return "∫ 1/x dx = ln|x| + C"

    return "Try inputs like: x^2, sin(x), cos(x), e^x, 1/x"

# Button
if st.button("Solve") and user_input:
    response = get_response(mode, user_input)

    st.session_state.messages.append(("You", user_input))
    st.session_state.messages.append(("Tutor", response, mode))

# Display chat
st.markdown("### 💬 Conversation")

for msg in st.session_state.messages:
    if msg[0] == "You":
        st.markdown(f"**🧑 You:** {msg[1]}")
    else:
        st.markdown(f"**🤖 Tutor ({msg[2]} mode):** {msg[1]}")

# Footer
st.markdown("---")
st.caption("Different modes demonstrate different teaching styles.")