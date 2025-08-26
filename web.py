import streamlit as st
import functions

todos = functions.get_todos()


def add_todo():
    new_todo = st.session_state["input_todo"] + "\n"
    todos.append(new_todo)
    functions.write_todos(todos)
    st.session_state["input_todo"] = ""


st.title("My Todo App")
st.subheader("This is my todo app")
st.write("This app is to increase your productivity")

for index, item in enumerate(todos):
    checkbox = st.checkbox(item, key=item)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[item]
        st.rerun()

st.text_input(label=" ",
              placeholder="Add new todo...",
              on_change=add_todo, key="input_todo")
