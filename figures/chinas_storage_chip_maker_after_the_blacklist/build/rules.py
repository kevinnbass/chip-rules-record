"""What has to hold between the numbers of this page."""


def facts(v, need):
    a = v['sales 2025']/v['sales 2023']
    need(round(a, 2) == 3.37, f'2025 to 2023 is {a:.2f}')
    b = v['flash sales 2024, Gartner']/v['flash sales 2022, Gartner']
    need(round(b, 1) == 2.7, f'2024 to 2022 is {b:.2f}')
    need([round(v[k]/100000, 1) for k in ('sales 2023', 'sales 2024', 'sales 2025')] == [18.7, 45.2, 63.2], 'billion yuan')
    yield f'Sales: 2025 is {a:.2f} times 2023. Gartner, flash memory: 2024 is {b:.1f} times 2022.'
