class StackMachine:
    def __init__(self):
        self.stack = []
        self.context = {}

    def execute(self, bytecode):
        """
        Execute a list of bytecode instructions.

        Args:
            bytecode (list): A list of instructions to execute.
        Returns:
            The result of the last executed instruction.
        """

        # TODO: divizion by zero and other edge cases
        self.stack = []
        operations = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }

        for token in bytecode:
            if isinstance(token, (int, float)):
                self.stack.append(token)
            elif token in self.context:
                self.stack.append(self.context[token])
            elif token in operations:
                b, a = self.stack.pop(), self.stack.pop()
                self.stack.append(operations[token](a, b))

        return self.stack[-1]
