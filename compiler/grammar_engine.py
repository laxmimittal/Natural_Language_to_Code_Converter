class GrammarEngine:

    def __init__(self, productions):
        """
        productions = {
            "S": [["A", "a"], ["b"]],
            ...
        }
        """
        self.productions = productions
        self.non_terminals = list(productions.keys())
        
        self.parsing_table = {}

    #  LEFT RECURSION REMOVAL
    def remove_left_recursion(self):

        new_productions = {}

        for nt in self.productions:
            alpha = []
            beta = []

            for prod in self.productions[nt]:
                if prod[0] == nt:
                    alpha.append(prod[1:])
                else:
                    beta.append(prod)

            if alpha:
                new_nt = nt + "'"
                new_productions[nt] = []
                new_productions[new_nt] = []

                for b in beta:
                    new_productions[nt].append(b + [new_nt])

                for a in alpha:
                    new_productions[new_nt].append(a + [new_nt])

                new_productions[new_nt].append(["ε"])
            else:
                new_productions[nt] = self.productions[nt]

        self.productions = new_productions
        return self.productions


    #  LEFT FACTORING
    def left_factoring(self):

        new_productions = {}

        for nt in self.productions:
            prods = self.productions[nt]

            prefix_map = {}

            for p in prods:
                prefix = p[0]
                prefix_map.setdefault(prefix, []).append(p)

            if any(len(v) > 1 for v in prefix_map.values()):
                new_nt = nt + "_fact"
                new_productions[nt] = []
                new_productions[new_nt] = []

                for prefix, group in prefix_map.items():
                    if len(group) > 1:
                        new_productions[nt].append([prefix, new_nt])
                        for g in group:
                            new_productions[new_nt].append(g[1:])
                    else:
                        new_productions[nt].append(group[0])
            else:
                new_productions[nt] = prods

        self.productions = new_productions
        return self.productions

    
    # FIRST SET
    
    
    
    #  PARSING TABLE + CONFLICT DETECTION
    def generate_parsing_table(self):

        conflicts = []

        for nt in self.productions:
            self.parsing_table[nt] = {}

            for prod in self.productions[nt]:
                first_symbol = prod[0]

                if first_symbol in self.productions:
                    terminals = self.first[first_symbol]
                else:
                    terminals = [first_symbol]

                for t in terminals:
                    if t in self.parsing_table[nt]:
                        conflicts.append((nt, t))
                    self.parsing_table[nt][t] = prod

        return self.parsing_table, conflicts
