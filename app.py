import streamlit as st

st.set_page_config(page_title="AI Assistant Demo", page_icon="🤖")

st.title("🤖 AI Assistant & Math Helper")
st.write("Welcome! Enter a topic, question, or math problem below.")

user_input = st.text_area("Your prompt / question:", placeholder="Example: Explain linear regression in simple words...")

mode = st.selectbox(
    "Select response style:",
    ["Simple Explanation", "Step-by-Step Breakdown", "Quick Summary"]
)

if st.button("Generate Response"):
    if not user_input.strip():
        st.warning("Please enter some text first.")
    else:
        st.success("Response Generated:")
        if mode == "Simple Explanation":
            st.write(f"**Simple Answer:** Here is a clear overview of *{user_input}* — break the problem into smaller parts, identify what is given, and apply the core rule step by step.")
        elif mode == "Step-by-Step Breakdown":
            st.markdown(f"""
            1. **Understand the Input:** `{user_input}`
            2. **Identify Key Terms / Variables:** List the main concepts involved.
            3. **Apply Logic / Formula:** Connect the concepts systematically.
            4. **Verify Result:** Double-check the final output.
            """)
        else:
            st.info(f"**Summary:** Key takeaway for *{user_input}* — focus on fundamentals and test with a simple example.")
          
