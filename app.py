import streamlit as st
from core.generator import generate, generate_from_input_with_tree
from visualization.tree import generate_tree
from core.intent_mapper import detect_topic
from assets import ui

st.set_page_config(page_title="CFG Chatbot", layout="wide")

ui.apply_styles()
ui.header()

# -------- INPUT FIRST --------
user_input = st.text_input("Type your message...")

# -------- LAYOUT --------
left, right = st.columns([1.2, 1])

with left:
    ui.hero_section()

    # -------- TALK BUTTON (random CFG) --------
    if st.button("Talk with Bot"):
        sentence, steps, tree = generate()

        st.session_state["sentence"] = sentence
        st.session_state["steps"] = steps
        st.session_state["tree"] = tree

    # -------- SEND BUTTON (input-based CFG) --------
    if st.button("Send"):
        if user_input:
            sentence, steps, tree = generate_from_input_with_tree(
                user_input,
                st.session_state.get("last_topic")
            )

            # 👉 store memory
            st.session_state["last_topic"] = detect_topic(user_input)

            st.session_state["sentence"] = sentence
            st.session_state["steps"] = steps
            st.session_state["tree"] = tree

    ui.chat_output(st.session_state.get("sentence"))

# -------- RIGHT PANEL --------
with right:
    talk, search, deriv, tree_btn = ui.right_panel()

    if talk:
        sentence, steps, tree = generate()
        st.session_state["sentence"] = sentence
        st.session_state["steps"] = steps
        st.session_state["tree"] = tree

    if deriv:
        st.session_state["show_derivation"] = True

    if tree_btn:
        st.session_state["show_tree"] = True

# -------- OUTPUT --------
st.divider()

if st.session_state.get("show_derivation"):
    st.subheader("Derivation")
    for step in st.session_state.get("steps", []):
        st.write(step)

if st.session_state.get("show_tree"):
    st.subheader("Parse Tree")
    graph = generate_tree(st.session_state.get("tree"))
    st.graphviz_chart(graph)