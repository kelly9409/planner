import calendar
import json
from datetime import datetime, timedelta, date, timezone

DAYS = ['월', '화', '수', '목', '금', '토', '일']
FNAME = 'plans.json'

def today():
    korea = timezone(timedelta(hours=9))
    return datetime.now().date()

def week_dates(day) :
    monday = day - timedelta(days=day.weekday())
    dates = []
    for i in range(7):
        dates.append(monday + timedelta(days=i))
    return dates

def month_board(year, month):
    return calendar.monthcalendar(year, month)

def add_plan(plans, day, text) :
    key = str(day)
    if key not in plans:
        plans[key] = []

    plans[key].append({'text' : text, 'done' : False})

def toggle_done(plans, day, i) :
    item = plans[str(day)][i]
    item['done'] = not item['done'] 

def count_done(plans, days) :
    done, total = 0, 0
    for d in days :
        for item in plans.get(str(d), []) :
            total += 1
            if item['done'] :
                done += 1
    return done, total

# [블록 7] 저장 · 불러오기 : 딕셔너리 ↔ plans.json
def save_plans(plans):
    with open(FNAME, 'w', encoding='utf-8') as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)
 
 
def load_plans():
    try:
        with open(FNAME, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
