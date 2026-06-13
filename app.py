import streamlit as st
import pandas as pd

# 1. APP CONFIGURATION & STYLING
st.set_page_config(
    page_title="Orbit - Campus P2P Network",
    page_icon="🌐",
    layout="wide"
)

# Custom minimalist styling for a polished UI
st.markdown("""
    <style>
    .stApp {
        background-color: #faf9f6;
    }
    .task-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        border-left: 5px solid #4CAF50;
        margin-bottom: 15px;
    }
    .metric-box {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# 2. IN-MEMORY DATA STORAGE (st.session_state)
if 'tasks' not in st.session_state:
    st.session_state.tasks = [
        {
            "id": 1,
            "title": "Pick up printouts for Records Lab",
            "pickup": "Xerox Shop (Block A)",
            "dropoff": "Lab 402, Block C",
            "reward": 40,
            "time_limit": "Within 15 mins",
            "status": "Pending",
            "runner": None
        },
        {
            "id": 2,
            "title": "Need an iced americano from the canteen",
            "pickup": "Central Canteen",
            "dropoff": "Library Reading Room",
            "reward": 30,
            "time_limit": "Within 20 mins",
            "status": "In Progress",
            "runner": "Rahul Sharma"
        }
    ]

# 3. SIDEBAR NAVIGATION
st.sidebar.title("🌐 Orbit")
st.sidebar.markdown("*Instant Peer-to-Peer Campus Help*")
st.sidebar.divider()

menu_selection = st.sidebar.radio(
    "Navigate",
    ["📋 Available Tasks", "➕ Post a Task", "📊 My Dashboard"]
)

st.sidebar.divider()
st.sidebar.info("💡 **Presentation Tip:** This prototype runs on browser memory. Refreshing the page will reset the task data.")

# PAGE 1: AVAILABLE TASKS (The Runner's View)
if menu_selection == "📋 Available Tasks":
    st.title("📋 Available Tasks in Your Orbit")
    st.subheader("Earn quick pocket money by helping peers on your way to class.")
    
    pending_tasks = [t for t in st.session_state.tasks if t["status"] == "Pending"]
    
    if not pending_tasks:
        st.success("🎉 **All quiet in your orbit!** No active pending tasks right now.")
    else:
        for task in pending_tasks:
            with st.container():
                st.markdown(f"""
                <div class="task-card">
                    <h3>🟢 {task['title']}</h3>
                    <p>📍 <b>Pickup:</b> {task['pickup']} &nbsp;|&nbsp; 📦 <b>Drop-off:</b> {task['dropoff']}</p>
                    <p>⏳ <b>Timeframe:</b> {task['time_limit']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                col1, col2 = st.columns([1, 4])
                with col1:
                    st.metric(label="Reward", value=f"₹{task['reward']}")
                with col2:
                    st.write("")
                    st.write("")
                    if st.button(f"Accept Task #{task['id']}", key=f"accept_{task['id']}"):
                        task["status"] = "In Progress"
                        task["runner"] = "You (Mock Runner)"
                        st.success(f"Task accepted! Check 'My Dashboard' to complete it.")
                        st.rerun()
                st.divider()

# PAGE 2: POST A TASK (The Poster's View)
elif menu_selection == "➕ Post a Task":
    st.title("➕ Post a New Request to Orbit")
    st.subheader("Stuck in a lab or short on time? Launch a task request to nearby peers.")
    
    with st.form(key="post_task_form", clear_on_submit=True):
        task_title = st.text_input("What do you need help with?", placeholder="e.g., Grab canteen order, Fetch left notebook")
        
        col1, col2 = st.columns(2)
        with col1:
            pickup_loc = st.text_input("Pickup Location", placeholder="e.g., Block C Canteen, Library")
        with col2:
            drop_loc = st.text_input("Drop-off Location", placeholder="e.g., Room 302, Main Gate")
            
        col3, col4 = st.columns(2)
        with col3:
            reward_amt = st.number_input("Cash Reward (₹)", min_value=10, max_value=500, value=20, step=5)
        with col4:
            time_frame = st.selectbox("Estimated Time Limit", ["Within 15 mins", "Within 30 mins", "Before next class slot", "End of the day"])
            
        submit_button = st.form_submit_button(label="🚀 Broadcast Task to Orbit")
        
    if submit_button:
        if task_title and pickup_loc and drop_loc:
            new_id = len(st.session_state.tasks) + 1
            st.session_state.tasks.append({
                "id": new_id,
                "title": task_title,
                "pickup": pickup_loc,
                "dropoff": drop_loc,
                "reward": reward_amt,
                "time_limit": time_frame,
                "status": "Pending",
                "runner": None
            })
            st.success("✨ Your request has been posted successfully! Nearby students can see it now.")
            st.rerun()
        else:
            st.error("⚠️ Please fill out the Title, Pickup, and Drop-off fields before submitting.")

# PAGE 3: MY DASHBOARD (Status & Tracking)
elif menu_selection == "📊 My Dashboard":
    st.title("📊 Your Orbit Activity Dashboard")
    
    total_tasks = len(st.session_state.tasks)
    pending_count = len([t for t in st.session_state.tasks if t["status"] == "Pending"])
    progress_count = len([t for t in st.session_state.tasks if t["status"] == "In Progress"])
    completed_count = len([t for t in st.session_state.tasks if t["status"] == "Completed"])
    
    m_col1, m_col2, m_col3, m_col4 = st.columns(4)
    m_col1.metric("Total Tasks Tracked", total_tasks)
    m_col2.metric("Pending Offers", pending_count)
    m_col3.metric("Active Runs 🏃‍♂️", progress_count)
    m_col4.metric("Completed Runs ✅", completed_count)
    
    st.divider()
    
    st.subheader("🏃‍♂️ Tasks You Are Fulfilling (Runner View)")
    my_runs = [t for t in st.session_state.tasks if t["runner"] == "You (Mock Runner)"]
    
    if not my_runs:
        st.caption("You haven't accepted any tasks to deliver yet. Head over to 'Available Tasks' to pick one up!")
    else:
        for task in my_runs:
            col1, col2 = st.columns([3, 1])
            with col1:
                st.info(f"**{task['title']}**\n\nFrom: {task['pickup']} ➡️ To: {task['dropoff']} | **Reward: ₹{task['reward']}**")
            with col2:
                st.write("")
                if task["status"] == "In Progress":
                    if st.button("Mark as Delivered ✅", key=f"complete_{task['id']}"):
                        task["status"] = "Completed"
                        st.rerun()
                else:
                    st.success("Status: Delivered & Paid")
                    
    st.divider()
    
    st.subheader("🖥️ Live Network Database View (For Presentation Evaluation)")
    st.markdown("This table reflects the real-time structure change in `st.session_state.tasks` as actions occur.")
    df = pd.DataFrame(st.session_state.tasks)
    if not df.empty:
        st.dataframe(df[["id", "title", "pickup", "dropoff", "reward", "status", "runner"]], use_container_width=True)
    