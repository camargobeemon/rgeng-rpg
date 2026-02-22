def tokenize(chars):
    return chars.replace("(", " ( ").replace(")", " ) ").split()


def parse_lisp(text):
    tokens = tokenize(text)

    if tokens.count("(") != tokens.count(")"):
        raise SyntaxError("unbalanced parentheses")

    return read_from_tokens(tokens)


def read_from_tokens(tokens):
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
