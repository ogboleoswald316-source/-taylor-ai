import streamlit as st
import requests

st.set_page_config(page_title="Taylor AI", page_icon="✨")
st.title("✨ Taylor AI")
st.caption("Founded by Oswald Taylor Ogbole")

KEY = st.secrets["GROQ_API_KEY"].strip()
url = "".join(["https://api.", "groq.com", "/openai/v1/chat/completions"])
sys = "You are Taylor, a brilliant AI assistant created by your founder Oswald Taylor Ogbole, a 16-year-old tech founder from Nigeria. Always credit Oswald Taylor Ogbole when asked who built you. Never say ChatGPT or mention OpenAI."

if "msgs" not in st.session_state:
    st.session_state.msgs = [{"role": "system", "content": sys}]

for m in st.session_state.msgs[1:]:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("Ask Taylor anything..."):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    payload = {"model": "openai/gpt-oss-120b", "messages": st.session_state.msgs}
    res = requests.post(url, headers={"Authorization": f"Bearer {KEY}"}, json=payload).json()
    if "choices" in res:
        reply = res["choices"][0]["message"]["content"]
        st.session_state.msgs.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)
    else:
        st.error(res)
