
import streamlit as st
import datetime
import json
from modules.utils import count_holidays_relative_to_today
from modules.llm_engine import get_llm_answer
def build_context(docs):
    """Combine retrieved text chunks or JSON into a single context block."""
    if not docs:
        return "No relevant information found."
    return "\n\n".join(docs)

def compute_month_counts(holiday_data):
    """Return dict {month_name: [holiday dicts]} robustly."""
    if isinstance(holiday_data, str):
        try:
            holiday_list = json.loads(holiday_data)
        except Exception:
            return {}
    else:
        holiday_list = holiday_data

    months = {}
    for h in holiday_list:
        if not isinstance(h, dict):
            continue
        m = h.get("month_name") or h.get("month")
        if not m and "date" in h:
            for fmt in ("%Y-%m-%d", "%d-%b-%Y", "%d-%m-%Y"):
                try:
                    d = datetime.datetime.strptime(h["date"], fmt)
                    m = d.strftime("%B")
                    break
                except Exception:
                    continue
        if not m:
            m = "Unknown"
        months.setdefault(m, []).append(h)
    return months

def answer_month_relative(question, holiday_data, today=None):
    """Answer month-based holiday questions (last/this/next month)."""
    if today is None:
        today = datetime.date.today()

    months = compute_month_counts(holiday_data)
    this_m = today.strftime("%B")
    last_m = (today.replace(day=1) - datetime.timedelta(days=1)).strftime("%B")
    next_m = (today.replace(day=28) + datetime.timedelta(days=4)).strftime("%B")

    q = question.lower()
    key = None
    if "last month" in q:
        key = last_m
    elif "this month" in q:
        key = this_m
    elif "next month" in q:
        key = next_m

    if not key:
        return None  

    holidays = months.get(key, [])
    count = len(holidays)

    summary = f"There are {count} holidays in {key}."
    if count > 0:
        items = "\n".join(
            [f"- {h.get('holiday')} ({h.get('date')})" for h in holidays]
        )
        full_text = summary + "\n" + items
    else:
        full_text = summary
    return full_text
def reasoning_layer(question, context):
    today = datetime.date.today()
    this_m = today.strftime("%B")
    last_m = (today.replace(day=1) - datetime.timedelta(days=1)).strftime("%B")
    next_m = (today.replace(day=28) + datetime.timedelta(days=4)).strftime("%B")

    reasoning_prompt = f"""
You are a smart reasoning assistant.
Today's date: {today.strftime("%d-%b-%Y")}

Clarification for date understanding:
- "this month or current month or present month or current period" means {this_m}.
- "last month or previous month or past month or prior month" means {last_m}.
- "next month or upcoming month or future month" means {next_m}.

Document data:
{context}

Question:
{question}

Answer factually and clearly using only the provided data.
"""
    return get_llm_answer(reasoning_prompt, context)


