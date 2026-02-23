import unittest
from core.stack_machine import StackMachine


class TestStackMachine(unittest.TestCase):
    def setUp(self):
        self.vm = StackMachine()
        self.vm.context = {"FORCE": 10, "LVL": 2}

    def test_sum_simple(self):
        """
        Test simple addition of two numbers.
        This expression calculates 5 + 3, which should equal 8.
        """

        bytecode = [5, 3, "+"]
        self.assertEqual(self.vm.execute(bytecode), 8)

    def test_multiply_simple(self):
        """
        Test simple multiplication of two numbers.
        This expression calculates 5 * 3, which should equal 15.
        """

        bytecode = [5, 3, "*"]
        self.assertEqual(self.vm.execute(bytecode), 15)

    def test_division_simple(self):
        """
        Test simple division of two numbers.
        This expression calculates 10 / 2, which should equal 5.
        """

        bytecode = [10, 2, "/"]
        self.assertEqual(self.vm.execute(bytecode), 5)

    def test_subtraction_simple(self):
        """
        Test simple subtraction of two numbers.
        This expression calculates 10 - 4, which should equal 6.
        """

        bytecode = [10, 4, "-"]
        self.assertEqual(self.vm.execute(bytecode), 6)

    def test_combined_operations(self):
        """
        Test a combination of operations.
        This expression calculates (5 + 3) * 2, which should equal 16.
        """

        bytecode = [5, 3, "+", 2, "*"]
        self.assertEqual(self.vm.execute(bytecode), 16)

    def test_sum_with_context(self):
        """
        Test addition using a variable from the context.
        This expression calculates FORCE + LVL, which should
        equal 10 + 2 = 12.
        """

        bytecode = ["FORCE", "LVL", "+"]
        self.assertEqual(self.vm.execute(bytecode), 12)

    def test_compound_expression_with_context(self):
        """
        Test a compound expression using variables from the context.
        This expression calculates (FORCE + 5) * LVL, which should
        equal (10 + 5) * 2 = 30.
        """

        bytecode = ["FORCE", 5, "+", "LVL", "*"]
        self.assertEqual(self.vm.execute(bytecode), 30)
