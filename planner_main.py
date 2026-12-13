from planner_utils import *
 
plans = load_plans()
day = today()
 
while True:
    # ① 이번 주 계획 출력
    print(f'\n===== {day} 주간 계획 =====')
    for d in week_dates(day):
        print(f'{d.month}/{d.day} {DAYS[d.weekday()]} :', end=' ')
        items = plans.get(str(d), [])
        for i in range(len(items)):
            mark = '□'
            if items[i]['done']:
                mark = '■'
            print(f'{i}.{mark} {items[i]["text"]}', end='  ')
        print()
    done, total = count_done(plans, week_dates(day))
    print(f'이번 주 달성 : {done} / {total}')

    # ② 메뉴 : 추가 · 완료 · 종료
    menu = input('1 추가  2 완료  0 종료 : ')
    if menu == '1':
        add_plan(plans, day, input('오늘 할 일 : '))
    elif menu == '2':
        toggle_done(plans, day, int(input('번호 : ')))
    elif menu == '0':
        break
    save_plans(plans)
