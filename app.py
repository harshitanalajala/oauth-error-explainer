import streamlit as st
import anthropic
from prompts import SYSTEM_PROMPT, build_prompt
from dotenv import load_dotenv

load_dotenv()
st.title("🔐 OAuth Error Explainer")
st.write("Paste your OAuth or SAML error below and get an instant explanation.")
error_input = st.text_area("Paste your error message here", height=150)

if st.button("Explain this error"):
    if error_input:
        with st.spinner("Analyzing your error..."):
            client = anthropic.Anthropic()
            message = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
                system=SYSTEM_PROMPT,
                messages=[
                    {"role": "user", "content": build_prompt(error_input)}
                ]
            )
            st.markdown(message.content[0].text)
    else:
        st.warning("Please paste an error message first.")