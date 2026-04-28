class IntermediateGenerator:

    def __init__(self, ast):
        self.ast = ast
        self.temp_count = 1

    def new_temp(self):
        t = f"t{self.temp_count}"
        self.temp_count += 1
        return t

    def generate(self):

        if not isinstance(self.ast, dict):
            return []

        t = self.ast.get("type")

        # ADD 
        if t == "add":
            t1 = self.new_temp()
            t2 = self.new_temp()
            t3 = self.new_temp()

            return [
                f"{t1} = {self.ast['a']}",
                f"{t2} = {self.ast['b']}",
                f"{t3} = {t1} + {t2}"
            ]

        # SUBTRACTION
        if t == "sub":
            t1 = self.new_temp()
            t2 = self.new_temp()
            t3 = self.new_temp()

            return [
                f"{t1} = {self.ast['a']}",
                f"{t2} = {self.ast['b']}",
                f"{t3} = {t1} - {t2}"
            ]

        # MULTIPLICATION
        if t == "mul":
            t1 = self.new_temp()
            t2 = self.new_temp()
            t3 = self.new_temp()

            return [
                f"{t1} = {self.ast['a']}",
                f"{t2} = {self.ast['b']}",
                f"{t3} = {t1} * {t2}"
            ]

        # DIVISION
        if t == "div":
            t1 = self.new_temp()
            t2 = self.new_temp()
            t3 = self.new_temp()

            return [
                f"{t1} = {self.ast['a']}",
                f"{t2} = {self.ast['b']}",
                f"{t3} = {t1} / {t2}"
            ]

        # POWER
        if t == "power":
            t1 = self.new_temp()
            t2 = self.new_temp()
            t3 = self.new_temp()

            return [
                f"{t1} = {self.ast['a']}",
                f"{t2} = {self.ast['b']}",
                f"{t3} = {t1} ^ {t2}"
            ]

        # MAX
        if t == "max":
            t1 = self.new_temp()
            t2 = self.new_temp()

            return [
                f"{t1} = {self.ast['a']}",
                f"{t2} = {self.ast['b']}",
                f"result = max({t1}, {t2})"
            ]

        # MIN
        if t == "min":
            t1 = self.new_temp()
            t2 = self.new_temp()

            return [
                f"{t1} = {self.ast['a']}",
                f"{t2} = {self.ast['b']}",
                f"result = min({t1}, {t2})"
            ]

        # EVEN / ODD
        if t == "even_odd":
            t1 = self.new_temp()

            return [
                f"{t1} = {self.ast['n']}",
                f"if {t1} % 2 == 0 goto EVEN",
                f"goto ODD"
            ]

        # FACTORIAL
        if t == "factorial":
            t1 = self.new_temp()

            return [
                f"{t1} = {self.ast['n']}",
                f"fact = 1",
                f"for i = 1 to {t1}",
                f"    fact = fact * i"
            ]

        # PRIME
        if t == "prime":
            t1 = self.new_temp()

            return [
                f"{t1} = {self.ast['n']}",
                f"isPrime = true",
                f"for i = 2 to sqrt({t1})",
                f"    if {t1} % i == 0 then isPrime = false"
            ]

        # PALINDROME
        if t == "palindrome":
            t1 = self.new_temp()

            return [
                f"{t1} = \"{self.ast['s']}\"",
                f"if {t1} == reverse({t1}) goto PALINDROME",
                f"goto NOT_PALINDROME"
            ]

        # 🔥 EVEN LOOP (NEW FEATURE — FIXED POSITION)
        if t == "even_loop":
            var = self.ast["var"]
            start = self.ast["start"]
            end = self.ast["end"]

            return [
                f"{var} = {start}",
                "L1:",
                f"if {var} > {end} goto L2",
                f"if {var} % 2 == 0 print {var}",
                f"{var} = {var} + 1",
                "goto L1",
                "L2:"
            ]

        # LOOP PRINT (OLD)
        if t == "loop_print":
            t1 = self.new_temp()

            return [
                f"{t1} = {self.ast['count']}",
                f"for i = 1 to {t1}",
                f"    print \"{self.ast['msg']}\""
            ]

        # SWAP
        if t == "swap":
            t1 = self.new_temp()

            return [
                f"{t1} = {self.ast['a']}",
                f"{self.ast['a']} = {self.ast['b']}",
                f"{self.ast['b']} = {t1}"
            ]

        # CONST
        if t == "const":
            return [f"result = {self.ast['value']}"]

        return []