import unittest
from core.parser import parse_lisp, tokenize, read_from_tokens


class TestParser(unittest.TestCase):
    def test_tokenize(self):
        """
        Test the tokenization of a simple Lisp expression.
        This transforms the expression "(+ 1 2)" into a list of tokens:
        ['(', '+', '1', '2', ')'].
        """

        self.assertEqual(tokenize("(+ 1 2)"), ["(", "+", "1", "2", ")"])

    def test_read_from_tokens(self):
        """
        Test the conversion of tokens into a list with the
        operator at the end. This transforms the token list
        ['(', '+', '1', '2', ')'] into [1, 2, '+'].
        """

        tokens = ["(", "+", "1", "2", ")"]
        self.assertEqual(read_from_tokens(tokens), [1, 2, "+"])

    def test_read_from_tokens_syntax_error(self):
        """
        Test that a syntax error is raised when there are no tokens
        left to read. This tests the case where an empty token list
        is passed to read_from_tokens.
        """

        with self.assertRaises(SyntaxError):
            read_from_tokens([])

    def test_parse_syntax_error(self):
        """
        Test that a syntax error is raised when the input is incomplete.
        This tests the expression "(+ 1 2" which is missing a closing
        parenthesis.
        """

        with self.assertRaises(SyntaxError):
            parse_lisp("(+ 1 2")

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
