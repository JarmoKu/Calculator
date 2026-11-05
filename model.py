from decimal import Decimal

values: list[str] = []
current_operator = ''
final_result: int | None = None


def add_value(value: str):
    match len(values):
        case 0:
            values.append(value)
        case 1:
            if current_operator != '':
                values.append(value)
                return
            values[0] += value
        case 2:
            if final_result is not None:
                reset()
                values.append(value)
                return
            values[1] += value
        case _:
            raise ValueError(f'More values than allowed: {len(values)}')


def sign_change():
    global final_result
    if final_result is not None:
        reset_and_toggle_result_negative(final_result)
        return
    value_count = len(values)
    match value_count:
        case 0:
            values.append('-0')
        case 1:
            toggle_operand_negative(value_count)
        case 2:
            toggle_operand_negative(value_count)
        case _:
            raise ValueError(f'More values than allowed: {len(values)}')


def toggle_operand_negative(value_count: int):
    last_value = values[value_count - 1]
    if last_value.count('-') == 0:
        values[value_count - 1] = '-' + last_value
    else:
        values[value_count - 1] = last_value.replace('-', '')


def reset_and_toggle_result_negative(result: int | float):
    temp = -result
    reset()
    values.append(str(int(temp)) if temp.is_integer() else str(temp))


def add_decimal():
    match len(values):
        case 0:
            values.append('0.')
        case 1:
            if current_operator != '':
                values.append('0.')
            elif values[0].count('.') == 0:
                values[0] += '.'
        case 2:
            if values[1].count('.') == 0:
                values[1] += '.'
        case _:
            raise ValueError(f'More values than allowed: {len(values)}')


def on_operator_pressed(operator: str):
    global current_operator
    if len(values) == 0:
        add_value('0')
    elif len(values) == 2 and current_operator != '':
        calculate_result()
        start_new_calculation_with_previous_result()
    elif len(values) == 1 and final_result is not None:
        start_new_calculation_with_previous_result()
    current_operator = operator


def start_new_calculation_with_previous_result():
    temp_result = final_result
    reset()
    add_value(str(temp_result))


def calculate_result():
    global final_result
    if len(values) == 0:
        values.append('0')
        final_result = 0
        return
    first_value = values[0]
    second_value = first_value if len(values) == 1 else values[1]
    final_result = binary_operation(first_value, second_value)


def get_result() -> int | float | None:
    return final_result


def binary_operation(first_operand: str, second_operand: str):
    first_operand = Decimal(first_operand)
    second_operand = Decimal(second_operand)
    match current_operator:
        case '+':
            return float(first_operand + second_operand)
        case '-':
            return float(first_operand - second_operand)
        case '×':
            return float(first_operand * second_operand)
        case '÷':
            return float(first_operand / second_operand)
        case '^':
            return float(first_operand ** second_operand)
        case _:
            return float(first_operand)


def calculate_unary_operation():
    if len(values) == 0:
        values.append('0')
    global final_result
    final_result = unary_operation()


def unary_operation():
    match current_operator:
        case '√':
            return float(Decimal(values[0])) ** 0.5
        case _:
            return 0


def reset():
    global values
    global current_operator
    global final_result
    final_result = None
    values.clear()
    current_operator = ''
