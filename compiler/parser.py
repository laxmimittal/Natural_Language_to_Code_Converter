class LL1Parser:

    def __init__(self, tokens):
        self.tokens = tokens + ["$"]
        self.index = 0
        self.stack = ["$", "S"]
        self.steps = []

    def current_token(self):
        return self.tokens[self.index]

    def record_step(self, action):
        self.steps.append({
            "stack": self.stack.copy(),
            "input": self.tokens[self.index:],
            "action": action
        })

    def parse(self):

        while len(self.stack) > 0:

            top = self.stack.pop()
            current = self.current_token()

            self.record_step(f"Top = {top}, Current = {current}")

            # TERMINALS

            if top == current:
                self.record_step(f"Match {current}")
                self.index += 1

            elif top == "NUM":
                if current.isdigit():
                    self.record_step(f"Match NUM ({current})")
                    self.index += 1
                else:
                    raise Exception("Syntax Error: Expected number")

            elif top == "ID":
                if current.isalpha():
                    self.record_step(f"Match ID ({current})")
                    self.index += 1
                else:
                    raise Exception("Syntax Error: Expected identifier")

            # START SYMBOL

            elif top == "S":

                if current in ["add", "sub", "mul", "div", "max", "min", "swap", "power"]:
                    self.stack.extend(["OP"])
                    self.record_step("Apply S → OP")

                elif current == "factorial":
                    self.stack.extend(["FACT"])
                    self.record_step("Apply S → FACT")

                elif current == "prime":
                    self.stack.extend(["PRIME"])
                    self.record_step("Apply S → PRIME")

                elif current == "repeat":
                    self.stack.extend(["LOOP"])
                    self.record_step("Apply S → LOOP")

                elif current == "even_odd":
                    self.stack.extend(["EVENODD"])
                    self.record_step("Apply S → EVENODD")

                elif current == "palindrome":
                    self.stack.extend(["PAL"])
                    self.record_step("Apply S → PAL")

                # 🔥 NEW FEATURE
                elif current == "for":
                    self.stack.extend(["FORLOOP"])
                    self.record_step("Apply S → FORLOOP")

                else:
                    raise Exception("Syntax Error: Invalid start symbol")

            # GENERIC OPERATION

            elif top == "OP":
                op = current
                self.stack.extend(["NUM", "and", "NUM", op])
                self.record_step(f"Apply OP → {op} NUM and NUM")

            # FACTORIAL

            elif top == "FACT":
                self.stack.extend(["NUM", "factorial"])
                self.record_step("Apply FACT → factorial NUM")

            # PRIME

            elif top == "PRIME":
                self.stack.extend(["NUM", "prime"])
                self.record_step("Apply PRIME → prime NUM")

            # EVEN / ODD

            elif top == "EVENODD":
                self.stack.extend(["NUM", "even_odd"])
                self.record_step("Apply EVENODD → even_odd NUM")

            # PALINDROME

            elif top == "PAL":
                self.stack.extend(["ID", "palindrome"])
                self.record_step("Apply PAL → palindrome ID")

            # LOOP (OLD)

            elif top == "LOOP":
                self.stack.extend(["ID", "print", "NUM", "repeat"])
                self.record_step("Apply LOOP → repeat NUM print ID")

            # 🔥 FIXED FORLOOP (CORRECT ORDER)

            elif top == "FORLOOP":
                self.stack.extend([
                    "for", "ID", "NUM", "to", "NUM", "print", "even", "ID"
                ][::-1])  # ✅ CRITICAL FIX
                self.record_step("Apply FORLOOP → for ID NUM to NUM print even ID")

            else:
                raise Exception("Syntax Error")

        return self.build_ast(), self.steps

    # AST BUILDER 

    def build_ast(self):

        t = self.tokens

        if t[0] in ["add", "sub", "mul", "div", "max", "min", "swap", "power"]:
            return {
                "type": t[0],
                "a": t[1],
                "b": t[3]
            }

        if t[0] == "factorial":
            return {"type": "factorial", "n": t[1]}

        if t[0] == "prime":
            return {"type": "prime", "n": t[1]}

        if t[0] == "even_odd":
            return {"type": "even_odd", "n": t[1]}

        if t[0] == "palindrome":
            return {"type": "palindrome", "s": t[1]}

        if t[0] == "repeat":
            return {
                "type": "loop_print",
                "count": t[1],
                "msg": t[3]
            }

        # 🔥 EVEN LOOP AST
        if t[0] == "for":
            return {
                "type": "even_loop",
                "var": t[1],
                "start": t[2],
                "end": t[4]
            }

        raise Exception("AST build error")