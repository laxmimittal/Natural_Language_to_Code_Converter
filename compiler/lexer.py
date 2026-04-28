import re

class Lexer:
    def __init__(self, text):
        self.text = text.lower()
        self.tokens = []

    def tokenize(self):
        words = re.findall(r'\w+', self.text)

        for word in words:

            if word in ["add", "sub", "mul", "div", "max", "min", "swap", "power"]:
                self.tokens.append((word, "KEYWORD"))

            elif word in ["for", "to", "print", "even", "repeat"]:
                self.tokens.append((word, "KEYWORD"))

            elif word in ["and"]:
                self.tokens.append((word, "OPERATOR"))

            elif word.isdigit():
                self.tokens.append((word, "NUMBER"))

            else:
                self.tokens.append((word, "IDENTIFIER"))

        return self.tokens

    # 🔥 ADD THIS METHOD
    def get_token_values(self):
        return [token[0] for token in self.tokens]