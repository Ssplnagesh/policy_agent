
import os
import json
import datetime
from dotenv import load_dotenv
import streamlit as st
from cryptography.fernet import Fernet  # add this line 
def save_uploaded_file(uploaded_file):
    """Save uploaded file to a local directory and return its path."""
    temp_dir = "uploaded_files"
    os.makedirs(temp_dir, exist_ok=True)
    file_path = os.path.join(temp_dir, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return file_path

def load_env():

    """Load environment variables from .env file."""
    load_dotenv()
    if not os.getenv("ENCRYPTION_KEY"):   #  add twi lines 
      st.warning("⚠️ ENCRYPTION_KEY not found in .env file")
def holidays_by_month(holiday_json):
    """Return dictionary {month_name: [holiday_names]} safely."""
    # Parse JSON even if passed as text
    if isinstance(holiday_json, str):
        try:
            data = json.loads(holiday_json)
        except Exception:
            
            return {}
    else:
        data = holiday_json

    months = {}
    for h in data:
        if not isinstance(h, dict):
            continue

        if "month_name" in h:
            m = h["month_name"]
        elif "month" in h:
            m = h["month"]
        elif "date" in h:
            date_str = h["date"]
            parsed = None
            for fmt in ("%Y-%m-%d", "%d-%b-%Y", "%d-%m-%Y"):
                try:
                    parsed = datetime.datetime.strptime(date_str, fmt)
                    break
                except Exception:
                    continue
            m = parsed.strftime("%B") if parsed else "Unknown"
        else:
            m = "Unknown"

        months.setdefault(m, []).append(
            h.get("holiday") or h.get("name") or "Unnamed Holiday"
        )

    return months


def count_holidays_relative_to_today(holiday_json):
    """Return number of holidays in last, this, and next month."""
    months = holidays_by_month(holiday_json)
    today = datetime.date.today()
    this_m = today.strftime("%B")
    last_m = (today.replace(day=1) - datetime.timedelta(days=1)).strftime("%B")
    next_m = (today.replace(day=28) + datetime.timedelta(days=4)).strftime("%B")

    return {
        "last": len(months.get(last_m, [])),
        "this": len(months.get(this_m, [])),
        "next": len(months.get(next_m, [])),
    }
