import re


class InfixToPostfix:
    def __init__(self):
        self.stack = []
        self.output = []

    def tokenization(self, expression):
        return re.findall(
            r'\d+(?:\.\d+)?|[a-zA-Z_]\w*|[+\-*/^()]',
            expression
        )

    def is_operand(self, token):
        return token not in ('+', '-', '*', '/', '^', '(', ')')

    def precedence(self, op):
        if op in ('+', '-'):
            return 1
        elif op in ('*', '/'):
            return 2
        elif op == '^':
            return 3
        return 0

    def infix_to_postfix(self, expression):

        self.stack = []
        self.output = []

        expression = self.tokenization(expression)

        for token in expression:

            if self.is_operand(token):
                self.output.append(token)

            elif token == '(':
                self.stack.append(token)

            elif token == ')':
                while self.stack and self.stack[-1] != '(':
                    self.output.append(self.stack.pop())

                self.stack.pop()

            else:
                while self.stack and (
                    self.precedence(self.stack[-1])
                    > self.precedence(token)
                    or (
                        self.precedence(self.stack[-1])
                        == self.precedence(token)
                        and token != '^'
                    )
                ):
                    self.output.append(self.stack.pop())

                self.stack.append(token)

        while self.stack:
            self.output.append(self.stack.pop())

        return ' '.join(self.output)


if __name__ == "__main__":
    converter = InfixToPostfix()

    expressions = [
        "2 + 3 * 4",
        "(2 + 3) * 4",
        "2 * 3 * 4",
        "2 ^ 3 ^ 2",
        "(2 ^ 3) ^ 2",
        "A + B * C",
        "A * (B + C)",
        "12 + 34 * 5"
    ]

    for expression in expressions:
        print("Infix:", expression)
        print("Postfix:", converter.infix_to_postfix(expression))
        print()
