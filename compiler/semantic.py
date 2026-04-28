class SemanticAnalyzer:

    def __init__(self, ast):
        self.ast = ast
        self.symbol_table = type('', (), {})()
        self.symbol_table.table = {}

    def check(self):

        if not isinstance(self.ast, dict):
            return

        node_type = self.ast.get("type")

        # BINARY OPERATIONS (add, sub, mul, div, power, max, min)
        if node_type in ["add", "sub", "mul", "div", "power", "max", "min"]:

            a = self.ast.get("a")
            b = self.ast.get("b")

            if not str(a).isdigit() or not str(b).isdigit():
                raise Exception(
                    f"Semantic Error: Invalid operands '{a}' and '{b}'"
                )

            if node_type == "div" and str(b) == "0":
                raise Exception("Semantic Error: Division by zero")

            self.symbol_table.table = {
                "a": {"value": a, "type": "int", "scope": "global"},
                "b": {"value": b, "type": "int", "scope": "global"}
            }

        # EVEN / ODD
        elif node_type == "even_odd":

            n = self.ast.get("n")

            if not str(n).isdigit():
                raise Exception(
                    f"Semantic Error: Even/Odd requires integer, got '{n}'"
                )

            self.symbol_table.table = {
                "n": {"value": n, "type": "int", "scope": "global"}
            }

        # FACTORIAL
        elif node_type == "factorial":

            n = self.ast.get("n")

            if not str(n).isdigit():
                raise Exception(
                    f"Semantic Error: Factorial requires integer, got '{n}'"
                )

            self.symbol_table.table = {
                "n": {"value": n, "type": "int", "scope": "global"}
            }

        # PRIME
        elif node_type == "prime":

            n = self.ast.get("n")

            if not str(n).isdigit():
                raise Exception(
                    f"Semantic Error: Prime check requires integer, got '{n}'"
                )

            self.symbol_table.table = {
                "n": {"value": n, "type": "int", "scope": "global"}
            }

        # PALINDROME
        elif node_type == "palindrome":

            s = self.ast.get("s")

            if not str(s).isalpha():
                raise Exception(
                    f"Semantic Error: Palindrome requires string, got '{s}'"
                )

            self.symbol_table.table = {
                "s": {"value": s, "type": "string", "scope": "global"}
            }

        # LOOP PRINT
        elif node_type == "loop_print":

            count = self.ast.get("count")
            msg = self.ast.get("msg")

            if not str(count).isdigit():
                raise Exception(
                    f"Semantic Error: Repeat count must be integer, got '{count}'"
                )

            self.symbol_table.table = {
                "count": {"value": count, "type": "int", "scope": "global"},
                "msg": {"value": msg, "type": "string", "scope": "global"}
            }

        # 🔥 EVEN LOOP (SCOPED SYMBOL TABLE)
        elif node_type == "even_loop":

            var = self.ast.get("var")
            start = self.ast.get("start")
            end = self.ast.get("end")

            if not str(start).isdigit() or not str(end).isdigit():
                raise Exception(
                    f"Semantic Error: Loop bounds must be integers, got '{start}' and '{end}'"
                )

            if int(start) > int(end):
                raise Exception("Semantic Error: start must be <= end")

            # Scoped symbol table (compiler-style)
            self.symbol_table.table = {
                "global": {},
                "loop_scope": {
                    var: {
                        "type": "int",
                        "scope": "loop",
                        "initialized": True
                    }
                }
            }

        # SWAP
        elif node_type == "swap":

            a = self.ast.get("a")
            b = self.ast.get("b")

            self.symbol_table.table = {
                "a": {"value": a, "type": "int", "scope": "global"},
                "b": {"value": b, "type": "int", "scope": "global"}
            }

        else:
            # don't crash system
            self.symbol_table.table = {}