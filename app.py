import streamlit as st
import pandas as pd

st.set_page_config(page_title="EventEase - Event Planner", page_icon="🎉", layout="wide")

st.title("🎉 EventEase - Shaadi & Event Planner")
st.write("Plan your Shaadi, Birthday, Mehndi or University Event easily!")

if "events" not in st.session_state:
    st.session_state.events = []
if "guests" not in st.session_state:
    st.session_state.guests = []
if "expenses" not in st.session_state:
    st.session_state.expenses = []
if "tasks" not in st.session_state:
    st.session_state.tasks = []

menu = st.sidebar.selectbox("Select Menu", ["🏠 Home", "➕ Create Event", "👥 Guest List", "💰 Budget", "✅ Checklist"])

if menu == "🏠 Home":
    st.header("My Events")
    if len(st.session_state.events) == 0:
        st.info("No event yet. Go to Create Event to add your first event!")
    else:
        for e in st.session_state.events:
            st.subheader(f"{e['name']} - {e['type']}")
            st.write(f"📅 Date: {e['date']} | 📍 Venue: {e['venue']}")
            st.write(f"💰 Total Budget: Rs. {e['budget']}")
            st.divider()
    st.header("📊 Dashboard")
    col1, col2, col3, col4 = st.columns(4)
    total_budget = sum([e['budget'] for e in st.session_state.events]) if st.session_state.events else 0
    total_spent = sum([x['amount'] for x in st.session_state.expenses]) if st.session_state.expenses else 0
    remaining = total_budget - total_spent
    col1.metric("Total Budget", f"Rs. {total_budget}")
    col2.metric("Total Spent", f"Rs. {total_spent}")
    col3.metric("Remaining", f"Rs. {remaining}")
    col4.metric("Total Guests", len(st.session_state.guests))

elif menu == "➕ Create Event":
    st.header("Create New Event")
    with st.form("event_form"):
        name = st.text_input("Event Name", placeholder="e.g. Ayesha's Mehndi")
        etype = st.selectbox("Event Type", ["Shaadi", "Mehndi", "Birthday", "University Event", "Baby Shower", "Other"])
        date = st.date_input("Event Date")
        venue = st.text_input("Venue", placeholder="e.g. Marquee, Islamabad")
        budget = st.number_input("Total Budget (Rs.)", min_value=0, step=1000)
        submit = st.form_submit_button("Create Event")
        if submit:
            st.session_state.events.append({"name": name, "type": etype, "date": str(date), "venue": venue, "budget": budget})
            st.success(f"Event '{name}' Created Successfully!")

elif menu == "👥 Guest List":
    st.header("Guest List")
    with st.form("guest_form"):
        gname = st.text_input("Guest Name")
        phone = st.text_input("Phone Number")
        status = st.selectbox("Status", ["Invited", "Confirmed", "Not Coming"])
        add = st.form_submit_button("Add Guest")
        if add:
            st.session_state.guests.append({"Name": gname, "Phone": phone, "Status": status})
            st.success("Guest Added!")
    if st.session_state.guests:
        st.dataframe(pd.DataFrame(st.session_state.guests), use_container_width=True)

elif menu == "💰 Budget":
    st.header("Budget & Expenses")
    with st.form("expense_form"):
        item = st.text_input("Expense For", placeholder="e.g. Food, Decor, Venue")
        amount = st.number_input("Amount (Rs.)", min_value=0, step=100)
        add_exp = st.form_submit_button("Add Expense")
        if add_exp:
            st.session_state.expenses.append({"Item": item, "amount": amount})
            st.success("Expense Added!")
    if st.session_state.expenses:
        df = pd.DataFrame(st.session_state.expenses)
        st.dataframe(df, use_container_width=True)
        st.bar_chart(df.set_index("Item"))

elif menu == "✅ Checklist":
    st.header("Event Checklist")
    task = st.text_input("Add New Task", placeholder="e.g. Book Hall, Order Cake")
    if st.button("Add Task"):
        if task:
            st.session_state.tasks.append(task)
    for t in st.session_state.tasks:
        st.checkbox(t)
