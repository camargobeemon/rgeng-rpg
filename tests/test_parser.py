import unittest
from core.parser import parse_lisp


class TestParser(unittest.TestCase):
    def test_parse_simple(self):
        """
        Test parsing a simple Lisp expression.
        This trasforms the expression "(+ 1 2)" into a list where the operator
        is at the end, resulting in [1, 2, '+'].
        """

        self.assertEqual(parse_lisp("(+ 1 2)"), [1, 2, "+"])

    def test_parse_nested(self):
        """
        Test parsing a nested Lisp expression.
        This transforms the expression "(+ 10 (* 2 5))" into a list where the
        operators are at the end, resulting in [10, 2, 5, '*', '+'].
        """

        self.assertEqual(parse_lisp("(+ 10 (* 2 5))"), [10, 2, 5, "*", "+"])

    def test_parse_with_context(self):
        """
        Test parsing a Lisp expression with context.
        This transforms the expression "(* LVL 10)" into a list where
        the operator is at the end, resulting in ['LVL', 10, '*'].
        """

        self.assertEqual(parse_lisp("(* LVL 10)"), ["LVL", 10, "*"])
