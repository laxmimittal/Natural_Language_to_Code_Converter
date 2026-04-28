class Optimizer:

    def __init__(self, ast):
        self.ast = ast

    def optimize(self):

        if not isinstance(self.ast, dict):
            return self.ast

        # CONSTANT FOLDING (ADD)
        if self.ast.get("type") == "add":
            a = self.ast.get("a")
            b = self.ast.get("b")

            if str(a).isdigit() and str(b).isdigit():
                return {
                    "type": "const",
                    "value": int(a) + int(b)
                }

        # 🔥 EVEN LOOP (PASS THROUGH)
        if self.ast.get("type") == "even_loop":
            return self.ast

        return self.ast