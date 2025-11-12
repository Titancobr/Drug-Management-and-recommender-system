# streamlit_app.py
import streamlit as st
import requests
import pandas as pd
import os
from typing import Optional


# -----------------------
# Configuration
# -----------------------
API = os.getenv("API_URL", "http://localhost:8000")
st.set_page_config(page_title="Drug Mgmt Dashboard", layout="wide", initial_sidebar_state="expanded")
# ----------------------------- #
# PAGE CONFIGURATION
# ----------------------------- #
st.set_page_config(
    page_title="Nexalyze - Intelligent Data Dashboard",
    page_icon="🌐",
    layout="wide"
)

# ----------------------------- #
# THEME SELECTOR
# ----------------------------- #
st.sidebar.header("🎨 Theme Customization")
theme = st.sidebar.selectbox(
    "Choose a Theme Color",
    ["Blue", "Purple", "Emerald", "Sunset"]
)

# Define color themes dynamically
themes = {
    "Blue": {
        "gradient": "linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #1e3c72)",
        "accent": "#3b82f6"
    },
    "Purple": {
        "gradient": "linear-gradient(-45deg, #3a0ca3, #7209b7, #b5179e, #4361ee)",
        "accent": "#a855f7"
    },
    "Emerald": {
        "gradient": "linear-gradient(-45deg, #004e92, #000428, #11998e, #38ef7d)",
        "accent": "#10b981"
    },
    "Sunset": {
        "gradient": "linear-gradient(-45deg, #ff512f, #dd2476, #f09819, #ff5858)",
        "accent": "#f97316"
    }
}

selected = themes[theme]
gradient_bg = selected["gradient"]
accent_color = selected["accent"]

# ----------------------------- #
# DYNAMIC CUSTOM CSS
# ----------------------------- #
st.markdown(f"""
<style>
@keyframes gradient {{
  0% {{background-position: 0% 50%;}}
  50% {{background-position: 100% 50%;}}
  100% {{background-position: 0% 50%;}}
}}
body, [class^="stAppViewContainer"] {{
  background: {gradient_bg};
  background-size: 400% 400%;
  animation: gradient 15s ease infinite;
  color: #ffffff;
  font-family: 'Poppins', sans-serif;
}}
h1, h2, h3 {{
  color: #fff !important;
  text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
  font-family: 'Poppins', sans-serif;
}}
section[data-testid="stSidebar"] {{
  background-color: rgba(10, 10, 20, 0.8);
  color: #fff;
}}
.card {{
  background: rgba(255, 255, 255, 0.15);
  padding: 20px;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.2);
  text-align: center;
  margin: 10px;
  backdrop-filter: blur(10px);
}}
div.stButton > button {{
  background-color: {accent_color};
  color: white;
  border-radius: 8px;
  border: none;
  padding: 10px 20px;
  transition: 0.3s;
  font-weight: 500;
}}
div.stButton > button:hover {{
  background-color: #fff;
  color: {accent_color};
  border: 2px solid {accent_color};
}}
</style>
""", unsafe_allow_html=True)


# -----------------------
# Custom CSS + Dynamic Theme
# -----------------------
# Sidebar: pick a theme color
st.sidebar.markdown("### 🎨 Select Theme Color")
theme_color = st.sidebar.color_picker("Choose your primary color", "#FF6F61")

# Dynamic CSS using the chosen theme color
st.markdown(f"""
<style>
/* Main header */
h1 {{
    text-align: center;
    color: {theme_color};
    font-family: 'Helvetica', sans-serif;
    text-shadow: 1px 1px 2px #888;
}}

/* Sub headers */
h2 {{
    color: {theme_color};
    font-weight: bold;
}}

/* Sidebar title */
.css-1d391kg h2 {{
    color: {theme_color};
}}

/* Buttons */
.stButton>button {{
    background: linear-gradient(90deg, {theme_color} 0%, #FFD700 100%);
    color: white;
    font-weight: bold;
    border-radius: 12px;
    padding: 0.6em 1.2em;
    box-shadow: 2px 2px 6px rgba(0,0,0,0.2);
}}
.stButton>button:hover {{
    background: linear-gradient(90deg, #FFD700 0%, {theme_color} 100%);
    color: white;
}}

/* Expander header */
.stExpanderHeader {{
    color: {theme_color};
    font-weight: bold;
    font-size: 16px;
}}

/* Dataframe container */
div[data-testid="stDataFrameContainer"] {{
    border: 2px solid {theme_color};
    border-radius: 12px;
    padding: 10px;
    background-color: #f9f9f9;
}}

/* Metric numbers */
.css-1vq4p4k {{
    color: {theme_color};
    font-weight: bold;
}}

/* Cards for recommendations */
.reco-card {{
    padding: 15px;
    margin-bottom: 10px;
    border-radius: 12px;
    border: 2px solid {theme_color};
    background: linear-gradient(120deg, #fff0f5 0%, #f0f8ff 100%);
    box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
}}
</style>
""", unsafe_allow_html=True)

# -----------------------
# Helpers: auth + API
# -----------------------
def token_headers():
    token = st.session_state.get("token")
    if token:
        return {"Authorization": f"Bearer {token}"}
    return {}

def api_get(path: str, params: dict = None):
    url = API.rstrip("/") + path
    r = requests.get(url, params=params, headers=token_headers(), timeout=15)
    if r.status_code == 401:
        st.warning("Unauthorized. Please login again.")
    r.raise_for_status()
    return r.json()

def api_post(path: str, data: dict = None, params: dict = None, json_body: bool = True):
    url = API.rstrip("/") + path
    headers = token_headers()
    if json_body:
        r = requests.post(url, json=data or {}, params=params, headers=headers, timeout=15)
    else:
        r = requests.post(url, data=data or {}, params=params, headers=headers, timeout=15)
    if r.status_code in (401,403):
        st.warning("Unauthorized / Forbidden.")
    r.raise_for_status()
    return r.json()

def api_put(path: str, id: Optional[int], data: dict):
    url = API.rstrip("/") + path + f"/{id}"
    r = requests.put(url, json=data, headers=token_headers(), timeout=15)
    if r.status_code in (401,403):
        st.warning("Unauthorized / Forbidden.")
    r.raise_for_status()
    return r.json()

def api_delete(path: str, id: int):
    url = API.rstrip("/") + path + f"/{id}"
    r = requests.delete(url, headers=token_headers(), timeout=15)
    if r.status_code in (401,403):
        st.warning("Unauthorized / Forbidden.")
    if r.status_code == 204:
        return {"message": "deleted"}
    r.raise_for_status()
    return r.json()

# -----------------------
# Auth: login / register
# -----------------------
def do_login(username: str, password: str):
    try:
        payload = {"username": username, "password": password}
        url = API.rstrip("/") + "/auth/login"
        r = requests.post(url, data=payload, timeout=15)
        if r.status_code != 200:
            st.error(f"Login failed: {r.text}")
            return False
        data = r.json()
        token = data.get("access_token") or data.get("token") or data.get("accessToken")
        if not token:
            st.error("Login succeeded but no token found in response.")
            return False
        st.session_state["token"] = token
        st.success("Logged in ✅")
        return True
    except Exception as e:
        st.error(f"Login error: {e}")
        return False

def do_register(username: str, password: str):
    try:
        url = API.rstrip("/") + "/auth/register"
        r = requests.post(url, json={"name": username, "password": password}, timeout=15)
        if r.status_code not in (200,201):
            st.error(f"Register failed: {r.text}")
            return False
        st.success("Registered successfully ✅. Please login.")
        return True
    except Exception as e:
        st.error(f"Register error: {e}")
        return False

# -----------------------
# Styled CRUD page
# -----------------------
def crud_page(title: str, endpoint: str, columns: list, create_fields: list):
    st.markdown(f"<h2 style='color:#6A5ACD'>{title}</h2>", unsafe_allow_html=True)
    cols = st.columns([2, 1])

    records_container = cols[0].container()  # container for records

    def load_records():
        with records_container:
            st.subheader("Records")
            try:
                data = api_get(endpoint)
                items = data.get("data") if isinstance(data, dict) and "data" in data else data
                if isinstance(items, list):
                    df = pd.json_normalize(items)
                    st.dataframe(df, use_container_width=True)
                else:
                    st.write(items)
            except Exception as e:
                st.error(f"Failed to load: {e}")

    load_records()  # initial load

    # -----------------------
    # Create / Update / Delete
    # -----------------------
    with cols[1]:
        st.subheader("Create / Update")

        # ----- Create -----
        with st.expander("Create New"):
            form = st.form(key=f"form_{endpoint}_create")
            new_data = {f: form.text_input(f.capitalize(), key=f"{endpoint}_create_{f}") for f in create_fields}
            submitted = form.form_submit_button("Create")
            if submitted:
                try:
                    for field in ["cost", "selling_price", "quantity"]:
                        if new_data.get(field):
                            new_data[field] = int(new_data[field]) if field=="quantity" else float(new_data[field])
                    api_post(endpoint, data=new_data)
                    st.success("Created ✅")
                    load_records()  # refresh display
                except Exception as e:
                    st.error(f"Create failed: {e}")

                # ----- Update / Delete -----
        with st.expander("Update / Delete"):
            uid = st.text_input("ID to update/delete", key=f"{endpoint}_uid")
            if uid:
                if st.button("Load", key=f"load_{uid}"):
                    try:
                        obj = api_get(f"{endpoint}/{uid}")
                        st.json(obj)
                    except Exception as e:
                        st.error(f"Fetch failed: {e}")

                if st.button("Delete", key=f"delete_{uid}"):
                    try:
                        api_delete(endpoint, int(uid))
                        st.success("Deleted ✅")
                        load_records()  # refresh display
                    except Exception as e:
                        st.error(f"Delete failed: {e}")

                # ✅ Fixed: Update form now has its own submit button
                with st.form(key=f"update_{endpoint}_{uid}"):
                    updated = {
                        f: st.text_input(f"New {f.capitalize()}", key=f"upd_{endpoint}_{f}_{uid}")
                        for f in create_fields
                    }
                    ok = st.form_submit_button("Update")  # <-- FIXED LINE
                    if ok:
                        for field in ["cost", "selling_price", "quantity"]:
                            if updated.get(field):
                                updated[field] = int(updated[field]) if field == "quantity" else float(updated[field])
                        updated = {k: v for k, v in updated.items() if v != ""}
                        try:
                            api_put(endpoint, int(uid), updated)
                            st.success("Updated ✅")
                            load_records()  # refresh display
                        except Exception as e:
                            st.error(f"Update failed: {e}")


# -----------------------
# Recommender page
# -----------------------
def recommender_page():
    st.markdown("<h2 style='color:#6A5ACD'>Recommender</h2>", unsafe_allow_html=True)
    symptoms = st.text_input("Describe symptoms (e.g. fever cough)", value="", placeholder="e.g. fever, headache")
    top_k = st.slider("Top K Recommendations", 1, 20, 5)
    if st.button("Recommend"):
        try:
            res = api_get("/recommend", params={"symptoms": symptoms, "top_k": top_k})
            recs = res.get("recommended_drugs") or res.get("recommended") or res
            if isinstance(recs, list) and recs:
                for d in recs:
                    st.markdown(
                        f"<div style='padding:10px; border:1px solid #FF69B4; border-radius:10px; margin-bottom:8px; background-color:#FFF0F5;'>"
                        f"<b>{d.get('name')}</b> ({d.get('dose')}) — {d.get('company_name')} [{d.get('type')}]"
                        f"</div>", unsafe_allow_html=True
                    )
                    if st.button(f"I used this ({d.get('drug_id')})", key=f"fb_{d.get('drug_id')}"):
                        try:
                            api_post("/feedback", data={"symptom": symptoms, "drug_id": d.get("drug_id")}, json_body=True)
                            st.success("Feedback recorded ✅")
                        except Exception as e:
                            st.error(f"Feedback failed: {e}")
            else:
                st.info("No recommendations found.")
        except Exception as e:
            st.error(f"Recommendation failed: {e}")

# -----------------------
# Analytics page
# -----------------------
def analytics_page():
    st.markdown("<h2 style='color:#6A5ACD'>Analytics</h2>", unsafe_allow_html=True)
    try:
        res = api_get("/analytics/sales_summary")
        if res:
            st.metric("Total Sales", res.get("total_sales", 0))
            st.metric("Total Revenue", res.get("total_revenue", 0))
        st.json(res)
    except Exception as e:
        st.error(f"Analytics fetch failed: {e}")

# -----------------------
# Main
# -----------------------
def main():
    st.sidebar.markdown("<h2 style='color:#20B2AA'>Menu</h2>", unsafe_allow_html=True)

    if "token" not in st.session_state:
        st.session_state["token"] = None

    menu = ["Login", "Dashboard"]
    choice = st.sidebar.radio("Navigation", menu)

    if choice == "Login":
        st.subheader("Login / Register")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Login")
            username = st.text_input("Username", key="login_user")
            password = st.text_input("Password", type="password", key="login_pass")
            if st.button("Login"):
                ok = do_login(username, password)
                if ok:
                    st.session_state["_refresh"] = not st.session_state.get("_refresh", False)
                    return
        with col2:
            st.markdown("### Register")
            ruser = st.text_input("New username", key="reg_user")
            rpass = st.text_input("New password", type="password", key="reg_pass")
            if st.button("Register"):
                ok = do_register(ruser, rpass)
                if ok:
                    st.success("Registered - you can log in now")

        if st.session_state.get("token"):
            st.success("You are logged in. Use the Dashboard from sidebar.")
            if st.button("Logout"):
                st.session_state["token"] = None
                st.session_state["_refresh"] = not st.session_state.get("_refresh", False)
                return

    else:
        if not st.session_state.get("token"):
            st.warning("You must log in first.")
            return

        page = st.sidebar.selectbox("Dashboard", ["Medicines","Suppliers","Purchases","Sales","Users","Customers","Messages","Feedback","Recommender","Analytics","Logout"])
        if page == "Logout":
            st.session_state["token"] = None
            st.session_state["_refresh"] = not st.session_state.get("_refresh", False)
            return

        if page == "Medicines":
            crud_page("Medicines", "/drugs", columns=None,
                      create_fields=["name","type","dose","cost","selling_price","production_date","expiry_date","quantity","company_name","composition"])
        elif page == "Suppliers":
            crud_page("Suppliers", "/suppliers", columns=None, create_fields=["name","address","phone"])
        elif page == "Purchases":
            crud_page("Purchases", "/purchases", columns=None, create_fields=["company_id","drug_id","date","quantity","cost"])
        elif page == "Sales":
            crud_page("Sales", "/sales", columns=None, create_fields=["drug_id","quantity","price","date"])
        elif page == "Users":
            crud_page("Users", "/users", columns=None, create_fields=["name","dob","phone","address","salary","password","role"])
        elif page == "Customers":
            crud_page("Customers", "/customers", columns=None, create_fields=["name","phone"])
        elif page == "Messages":
            crud_page("Messages", "/messages", columns=None, create_fields=["from_user","to_user","text"])
        elif page == "Feedback":
            crud_page("Feedback", "/feedback", columns=None, create_fields=["symptom","drug_id","count"])
        elif page == "Recommender":
            recommender_page()
        elif page == "Analytics":
            analytics_page()

if __name__ == "__main__":
    main()
