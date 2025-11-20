import datetime
import json

def filter_by_relative_month(json_data: str, relation: str):
    """Return list of holidays for this/next/last month based on today."""
    data = json.loads(json_data)
    today = datetime.date.today()
    # Work out current, last, next months numerically
    this_month = today.month
    last_month = 12 if this_month == 1 else this_month - 1
    next_month = 1 if this_month == 12 else this_month + 1

    # Map relation → target month
    mapping = {
        "this": this_month,
        "last": last_month,
        "next": next_month
    }
    target = mapping.get(relation.lower())
    return [h for h in data if int(h.get("month_number", 0)) == target]
