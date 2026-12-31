"""What has to hold between the numbers of this page."""


def facts(v, need):
    need(v['chips, Meituan'] == 50000 and v['chips, China Telecom'] == 8192, 'chips')
    need(v['parameters, Meituan'] == 1.6 and v['parameters, China Telecom'] == 285, 'parameters')
    yield 'Meituan: 50,000 chips, 1.6 trillion parameters. China Telecom: 8,192 chips, 285 billion.'
