from datetime import datetime


def validate_date(value: str) -> bool:
    try:
        datetime.strptime(value, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def validate_time(value: str) -> bool:
    try:
        datetime.strptime(value, '%H:%M')
        return True
    except ValueError:
        return False


def validate_duration(value: str) -> bool:
    return validate_time(value)


def input_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print('Input cannot be empty. Please try again.')


def input_int(prompt: str, min_value: int = None) -> int:
    while True:
        try:
            value = int(input(prompt))
            if min_value is not None and value < min_value:
                print(f'Value must be at least {min_value}.')
                continue
            return value
        except ValueError:
            print('Invalid number. Please enter an integer.')


def input_float(prompt: str, min_value: float = None) -> float:
    while True:
        try:
            value = float(input(prompt))
            if min_value is not None and value < min_value:
                print(f'Value must be at least {min_value}.')
                continue
            return value
        except ValueError:
            print('Invalid number. Please enter a numeric value.')


def input_date(prompt: str) -> str:
    while True:
        value = input_non_empty(prompt)
        if validate_date(value):
            return value
        print('Invalid date. Format must be YYYY-MM-DD.')


def input_time(prompt: str) -> str:
    while True:
        value = input_non_empty(prompt)
        if validate_time(value):
            return value
        print('Invalid time. Format must be HH:MM.')
