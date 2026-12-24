import re

variables = {}


class Parser:
    def __init__(self, text):
        self.tokens = re.findall(r"\d+|\S", text) + ["END"]

    def next(self):
        return self.tokens.pop(0)

    def expression(self):
        value = self.term()
        while self.tokens[0] in "*/":
            if self.next() == "*":
                value *= self.term()
            else:
                value = int(value / self.term())
        return value

    def term(self):
        value = self.factor()
        while self.tokens[0] in "+-":
            if self.next() == "+":
                value += self.factor()
            else:
                value -= self.factor()
        return value

    def factor(self):
        token = self.next()
        if token == "-":
            return -self.factor()
        if token == "(":
            value = self.expression()
            self.expect(")")
            return value
        if token.isdigit():
            return int(token)
        if len(token) == 1 and token.isalpha():
            return variables.get(token, 0)
        raise SyntaxError

    def expect(self, token):
        if self.next() != token:
            raise SyntaxError

    def statement(self):
        target = None
        if self.tokens[1:2] == ["="] and self.tokens[0].isalpha():
            target = self.next()
            self.next()
        value = self.expression()
        self.expect("END")
        if target:
            variables[target] = value
        else:
            print(value)


for _ in range(int(input())):
    try:
        Parser(input()).statement()
    except (SyntaxError, ZeroDivisionError):
        print("ERROR")
