NEGATIVE_DATA_FOR_AUTHORIZE = [
    {'name': 55},
    {'name': True},
    {'name': 3.14},
    {'name': {'name': ''}},
    {'name': ['Zarina']},
    {},
    None,
    {'name': ''},
    {'name': ' '},
    {'name': (1, 2, 3)},
    {'name': '张伟%%!!!'},
    {'name': '<script>alert(1)</script>'},
    {'': ''}
]
POSITIVE_DATA_FOR_AUTHORIZE = [
    {'name': 'Zarina'},
    {'name': 'Zarina'},
    {'name': 'a'},
    {'name': 'a' * 10000},
    {'name': 'Zarina', 'age': 25},
    {'name': 'Zarina', 'admin': True},
]
