"""What has to hold between the numbers of this page."""


def facts(v, need):
    fall = 1-v['November 2025']/v['November 2024']
    need(round(100*fall) == 59, f'November fell by {100*fall:.1f}%')
    a, b = [sum(v[f'{m} {y}'] for m in ('October', 'November', 'December')) for y in (2024, 2025)]
    need((a, b) == (233392, 193361) and round(100*(1-b/a)) == 17, f'three months {a} {b}')
    need(v['December 2025'] > v['December 2024'], 'December')
    yield f'November 2025 is {100*fall:.0f}% below November 2024. Three months: {b:,.0f} against {a:,.0f}.'
