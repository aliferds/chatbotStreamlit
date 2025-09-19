import streamlit as st
from openai import OpenAI

model = OpenAI(api_key=OPENAI_KEY)

if not "interaction" in st.session_state:
  st.session_state["interaction"] = 0

st.write('Chatbot com IA')

if not "msg_list" in st.session_state:
    st.session_state["msg_list"] = []

for msg in st.session_state["msg_list"]:
    role = msg["role"]
    content = msg["content"]
    st.chat_message(role).write(content)

user_msg = st.chat_input("Escreva sua msg aqui..")

if user_msg:
  st.chat_message("user").write(user_msg)
  message = {"role": "user", "content": user_msg}
  st.session_state["msg_list"].append(message)

  response_model = model.chat.completions.create(
    messages=st.session_state["msg_list"],
    model="gpt-4o"
  )
  response_ai = response_model.choices[0].message.content
  st.session_state["interaction"]+=1

  # exibir a resposta da IA na tela
  st.chat_message("assistant").write(response_ai)
  message_ai = {"role": "assistant", "content": response_ai}
  st.session_state["msg_list"].append(message_ai)
