import unittest
import model

test_values = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
test_operators = ['+', '-', '×', '÷', '^', '√']

class TestModel(unittest.TestCase):
    def test_addition_handle_decimal_precision(self):
        result = self.calculate(['1', '.', '1', '+', '2', '.', '2'])
        self.assertEqual(result, 3.3)
        model.reset()

    def test_chained_operations_respect_order(self):
        result = self.calculate(['1', '+', '2', '+', '3'])
        self.assertEqual(result, 6)
        model.reset()

    def test_addition_without_adding_first_value_return_second_value(self):
        self.use_test_input(['+', '5', '='])
        self.assertEqual(model.get_result(), 5)
        model.reset()

    def test_subtraction_return_difference(self):
        result = self.calculate(['1', '-', '2'])
        self.assertEqual(result, -1)
        model.reset()

    def test_multiplication_return_product(self):
        result = self.calculate(['2', '×', '4'])
        self.assertEqual(result, 8)
        model.reset()

    def test_power_of_without_first_value_return_zero(self):
        self.use_test_input(['^', '2', '='])
        self.assertEqual(model.get_result(), 0)
        model.reset()

    def test_power_of_return_power(self):
        self.use_test_input(['5', '^', '2', '='])
        self.assertEqual(model.get_result(), 25)
        model.reset()

    def test_chained_power_of_respect_order(self):
        self.use_test_input(['2', '^', '2', '=', '^', '2', '='])
        self.assertEqual(model.get_result(), 16)
        model.reset()

    def test_division_return_quotient(self):
        result = self.calculate(['1', '5', '÷', '5'])
        self.assertEqual(result, 3)
        model.reset()

    def test_model_reset_set_values_and_operator_to_default_values(self):
        self.use_test_input(['1', '5', '÷', '5'])
        model.reset()
        self.assertEqual(model.current_operator, '')
        self.assertEqual(model.values, [])
        model.reset()

    def test_display_after_adding_decimal_shows_zero_and_decimal(self):
        self.use_test_input(['.'])
        self.assertEqual(model.values[0], '0.')
        model.reset()

    def test_display_after_adding_one_and_decimal_point_shows_one_and_decimal_point(self):
        self.use_test_input(['1','.'])
        self.assertEqual(model.values[0], '1.')
        model.reset()

    def test_decimal_as_first_input_in_second_value_expect_decimal_point_added_to_second_value(self):
        self.use_test_input(['1', '+', '.'])
        self.assertEqual(model.values, ['1', '0.'])
        model.reset()

    def test_decimal_as_second_input_in_second_value_expect_decimal_point_added_to_second_value(self):
        self.use_test_input(['1', '+', '1', '.'])
        self.assertEqual(model.values, ['1', '1.'])
        model.reset()

    def test_adding_decimal_point_to_operand_that_has_one_expect_no_change(self):
        self.use_test_input(['1', '.', '.', '+', '2', '.', '.'])
        self.assertEqual(model.values, ['1.', '2.'])
        model.reset()

    def test_adding_decimal_point_to_first_and_second_operand(self):
        result = self.calculate(['2', '.', '1', '+', '4', '.', '2'])
        self.assertEqual(model.values, ['2.1', '4.2'])
        self.assertEqual(result, 6.3)
        model.reset()

    def test_sign_change_without_entering_value_return_negative_zero_then_positive(self):
        self.use_test_input(['+/-'])
        self.assertEqual(model.values[0], '-0')
        self.use_test_input(['+/-'])
        self.assertEqual(model.values[0], '0')
        model.reset()

    def test_sign_change_on_first_operand_change_value_negative_then_positive(self):
        self.use_test_input(['2', '4', '+/-'])
        self.assertEqual(model.values[0], '-24')
        self.use_test_input(['+/-'])
        self.assertEqual(model.values[0], '24')
        model.reset()

    def test_sign_change_on_second_operand_change_value_negative_then_positive(self):
        self.use_test_input(['2', '+', '4', '+/-'])
        self.assertEqual(model.values[1], '-4')
        self.use_test_input(['+/-'])
        self.assertEqual(model.values[1], '4')
        model.reset()

    def test_add_negative_value_return_sum(self):
        result = self.calculate(['5', '+/-', '+', '3'])
        self.assertEqual(result, -2)
        model.reset()

    def test_subtracting_negative_value_return_difference(self):
        result = self.calculate(['2', '4', '-', '5', '6', '+/-'])
        self.assertEqual(result, 80)
        model.reset()

    def test_multiplication_with_negative_value_return_product(self):
        result = self.calculate(['2', '×', '5', '+/-'])
        self.assertEqual(result, -10)
        model.reset()

    def test_division_with_negative_value_return_quotient(self):
        result = self.calculate(['1', '5', '÷', '5', '+/-'])
        self.assertEqual(result, -3)
        model.reset()

    def test_changing_result_negative_and_back_to_positive(self):
        self.use_test_input(['2', '+', '5', '=', '+/-', '+', '2', '='])
        self.assertEqual(model.get_result(), -5)
        self.use_test_input(['+/-'])
        self.assertEqual(model.values[0], '5')
        model.reset()

    def test_get_result_before_entering_any_values_return_zero(self):
        model.calculate_result()
        result = model.get_result()
        self.assertEqual(model.values[0], '0')
        self.assertEqual(result, 0)
        model.reset()

    def test_get_result_after_entering_one_value_return_that_value(self):
        result = self.calculate(['2'])
        self.assertEqual(result, 2)
        model.reset()

    def test_addition_without_second_value_return_first_value_added_to_itself(self):
        result = self.calculate(['2', '+'])
        self.assertEqual(result, 4)
        model.reset()

    def test_square_root_return_square_root(self):
        self.use_test_input(['9', '√'])
        self.assertEqual(model.final_result, 3)
        model.reset()

    @staticmethod
    def use_test_input(test_inputs: list[str]):
        for test_input in test_inputs:
            if test_input in test_values:
                model.add_value(test_input)
                continue
            if test_input in test_operators:
                model.on_operator_pressed(test_input)
                if test_input == '√':
                    model.calculate_unary_operation()
                continue
            match test_input:
                case '.':
                    model.add_decimal()
                case '+/-':
                    model.sign_change()
                case '=':
                    model.calculate_result()
                case _:
                    raise ValueError(f'Not a valid input: {test_input}')

    def calculate(self, test_inputs: list[str]) -> float | int | None:
        self.use_test_input(test_inputs)
        model.calculate_result()
        result = model.get_result()
        return result

if __name__ == '__main__':
    unittest.main()
