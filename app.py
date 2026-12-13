import streamlit as st
from planner_utils import *
 
st.set_page_config(page_title='나의 계획표', layout='wide')
 
# ① 상태 준비 : 처음 한 번만 파일에서 읽는다
if 'plans' not in st.session_state:
    st.session_state.plans = load_plans()
plans = st.session_state.plans
 
def check(day, i):
    toggle_done(plans, day, i)
    save_plans(plans)

# ② 사이드바 : 날짜 고르기 · 할 일 추가
st.sidebar.header('📅 날짜와 할 일')
day = st.sidebar.date_input('날짜', value=today())
text = st.sidebar.text_input('할 일')
if st.sidebar.button('추가', width='stretch'):
    if text.strip() != '':
        add_plan(plans, day, text.strip())
        save_plans(plans)
        st.sidebar.success(f'{day} 에 추가!')
 
st.title('🗓️ 나의 계획표')
tab1, tab2 = st.tabs(['주간', '월간'])

with tab1:
    dates = week_dates(day)
    done, total = count_done(plans, dates)
    if total > 0:
        st.progress(done / total, text=f'이번 주 달성 {done} / {total}')
    cols = st.columns(7)
    for k in range(7):
        d = dates[k]
        with cols[k]:
            title = f'{DAYS[k]} {d.month}/{d.day}'
            if d == today():
                title = '⭐ ' + title
            st.markdown(f'**{title}**')
            items = plans.get(str(d), [])
            for i in range(len(items)):
                st.checkbox(items[i]['text'], value=items[i]['done'],
                            key=f'{d}_{i}', on_change=check, args=(d, i))
# ④ 월간 : 달력 판 + 날짜별 할 일 수
with tab2:
    st.subheader(f'{day.year}년 {day.month}월')
    head = st.columns(7)
    for k in range(7):
        head[k].markdown(f'**{DAYS[k]}**')
    for week in month_board(day.year, day.month):
        cols = st.columns(7)
        for k in range(7):
            n = week[k]
            if n == 0:
                continue
            d = date(day.year, day.month, n)
            done, total = count_done(plans, [d])
            label = str(n)
            if total > 0:
                label += f'  📌{done}/{total}'
            if d == today():
                label = '⭐' + label
            cols[k].container(border=True).write(label)


