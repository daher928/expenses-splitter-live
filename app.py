import streamlit as st

from expense_splitter import ExpenseTracker

st.set_page_config(page_title="Expense Splitter")
st.title("Expense Splitter")

if "tracker" not in st.session_state:
    st.session_state.tracker = ExpenseTracker()

tracker: ExpenseTracker = st.session_state.tracker

st.header("Members")

with st.form("add_member", clear_on_submit=True):
    name = st.text_input("Name")
    if st.form_submit_button("Add member"):
        try:
            tracker.add_member(name)
        except ValueError as exc:
            st.error(str(exc))

for member in tracker.members:
    col_name, col_remove = st.columns([4, 1])
    col_name.write(member)
    if col_remove.button("Remove", key=f"remove-{member}"):
        try:
            tracker.remove_member(member)
            st.rerun()
        except ValueError as exc:
            st.error(str(exc))

if not tracker.members:
    st.info("No members yet. Add your trip mates above.")
