class ASTBuilder:

    def __init__(self, ast):
        self.ast = ast

    def build(self):

        t = self.ast.get("type")

        # ADD
        if t == "add":
            return {
                "node": "ADD",
                "children": [
                    {"node": self.ast["a"]},
                    {"node": "+"},
                    {"node": self.ast["b"]}
                ]
            }

        # SUBTRACTION
        if t == "sub":
            return {
                "node": "SUB",
                "children": [
                    {"node": self.ast["a"]},
                    {"node": "-"},
                    {"node": self.ast["b"]}
                ]
            }

        # MULTIPLICATION
        if t == "mul":
            return {
                "node": "MUL",
                "children": [
                    {"node": self.ast["a"]},
                    {"node": "*"},
                    {"node": self.ast["b"]}
                ]
            }

        # DIVISION
        if t == "div":
            return {
                "node": "DIV",
                "children": [
                    {"node": self.ast["a"]},
                    {"node": "/"},
                    {"node": self.ast["b"]}
                ]
            }

        # POWER
        if t == "power":
            return {
                "node": "POWER",
                "children": [
                    {"node": self.ast["a"]},
                    {"node": "^"},
                    {"node": self.ast["b"]}
                ]
            }

        # MAX
        if t == "max":
            return {
                "node": "MAX",
                "children": [
                    {"node": self.ast["a"]},
                    {"node": self.ast["b"]}
                ]
            }

        # MIN
        if t == "min":
            return {
                "node": "MIN",
                "children": [
                    {"node": self.ast["a"]},
                    {"node": self.ast["b"]}
                ]
            }

        # SWAP
        if t == "swap":
            return {
                "node": "SWAP",
                "children": [
                    {"node": self.ast["a"]},
                    {"node": self.ast["b"]}
                ]
            }

        # FACTORIAL
        if t == "factorial":
            return {
                "node": "FACTORIAL",
                "children": [
                    {"node": self.ast["n"]}
                ]
            }

        # PRIME
        if t == "prime":
            return {
                "node": "PRIME",
                "children": [
                    {"node": self.ast["n"]}
                ]
            }

        # EVEN / ODD
        if t == "even_odd":
            return {
                "node": "EVEN_ODD",
                "children": [
                    {"node": self.ast["n"]}
                ]
            }

        # PALINDROME
        if t == "palindrome":
            return {
                "node": "PALINDROME",
                "children": [
                    {"node": self.ast["s"]}
                ]
            }

        # LOOP PRINT
        if t == "loop_print":
            return {
                "node": "LOOP",
                "children": [
                    {"node": self.ast["count"]},
                    {"node": "PRINT"},
                    {"node": self.ast["msg"]}
                ]
            }

        # 🔥 EVEN LOOP (PROPER COMPILER STRUCTURE)
        if t == "even_loop":
            return {
                "node": "FOR",
                "children": [
                    {
                        "node": "INIT",
                        "children": [
                            {"node": self.ast["var"]},
                            {"node": "="},
                            {"node": self.ast["start"]}
                        ]
                    },
                    {
                        "node": "CONDITION",
                        "children": [
                            {"node": self.ast["var"]},
                            {"node": "<="},
                            {"node": self.ast["end"]}
                        ]
                    },
                    {
                        "node": "BODY",
                        "children": [
                            {
                                "node": "IF",
                                "children": [
                                    {"node": f"{self.ast['var']} % 2 == 0"},
                                    {
                                        "node": "PRINT",
                                        "children": [
                                            {"node": self.ast["var"]}
                                        ]
                                    }
                                ]
                            }
                        ]
                    }
                ]
            }

        # CONSTANT (OPTIMIZER SUPPORT)
        if t == "const" or t == "constant":
            return {
                "node": str(self.ast["value"])
            }

        # DEFAULT
        return {"node": "UNKNOWN"}