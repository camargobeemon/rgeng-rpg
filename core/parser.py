def tokenize(chars):
    """
    Convert a string of characters into a list of tokens.

    Args:
        chars (str): The string to tokenize.
    Returns:
        list: A list of tokens.
    """

    return chars.replace("(", " ( ").replace(")", " ) ").split()


def parse_lisp(text):
    """
    Parse a Lisp expression from a string.

    Args:
        text (str): The string to parse.
    Returns:
        list: The parsed expression as a nested list.
    Raises:
        SyntaxError: If the expression is malformed.
    """

    tokens = tokenize(text)

    if tokens.count("(") != tokens.count(")"):
        raise SyntaxError("unbalanced parentheses")

    return read_from_tokens(tokens)


def read_from_tokens(tokens):
    """
    Read an expression from a sequence of tokens.

    Args:
        tokens (list): A list of tokens to read from.
    Returns:
        list: The parsed expression as a nested list.
    Raises:
        SyntaxError: If the expression is malformed.
    """

    if len(tokens) == 0:
        raise SyntaxError("unexpected EOF")

    token = tokens.pop(0)

    if token == "(":
        operation = tokens.pop(0)
        args = []

        while tokens[0] != ")":
            args.extend(read_from_tokens(tokens))
        tokens.pop(0)
        return args + [operation]
    else:
        try:
            return [float(token)] if "." in token else [int(token)]
        except ValueError:
            return [token]
