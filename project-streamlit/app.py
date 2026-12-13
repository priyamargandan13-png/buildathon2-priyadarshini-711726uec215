"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""
import streamlit as st

# ---------- 1. Page setup ----------
# TODO: your app's name and an emoji
st.set_page_config(page_title="Snack Recommender", page_icon="🍿")


# ---------- 2. Memory (session_state) ----------
# Everything your app must REMEMBER between clicks goes here.
# (Remember: every click reruns this whole file from the top.)
# TODO: add what your app needs, e.g. st.session_state.score = 0
if "entries" not in st.session_state:
    st.session_state.entries = []


# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("About")
    st.write("Mixed snack suggestions by Priyadarshini")
 #---------- 4. Title ----------
st.title("🍿 Priyadarshini's Snack Recommender")
st.caption("Find mixed snacks and save your favorites.")


# ---------- 5. Inputs ----------
# TODO: replace with your inputs (text_input, number_input, selectbox, slider...)
text = st.selectbox("Choose a snack", ["Pani Puri", "Kaalan", "Egg puff", "Momos", "Samosa",]) 




# ---------- 6. Action + logic ----------
# TODO: replace with what should happen when the user clicks
if st.button("Add to favorites"):
    if text:
        st.session_state.entries.append(text)
        st.success(f"Added: {text}")
    else:
        st.warning("Please type something first.")


# ---------- 7. Output ----------
# TODO: show your results: st.write, st.metric, st.table, st.bar_chart...
st.metric("Favorite count", len(st.session_state.entries))
st.subheader("My Favorite Snacks")
if st.session_state.entries:
    for number, item in enumerate(st.session_state.entries, start=1):
        st.write(f"{number}. {item}")
else:
    st.info("No favorites added yet.")
