class Grammar:

    def __init__(self):
        # Grammar definition (LL1 compatible)
        self.productions = {
            "S": [["ADD"], ["FACT"], ["PRIME"], ["LOOP"]],
            "ADD": [["add", "NUM", "and", "NUM"]],
            "FACT": [["factorial", "NUM"]],
            "PRIME": [["prime", "NUM"]],
            "LOOP": [["repeat", "NUM", "print", "ID"]],
        }

        self.non_terminals = list(self.productions.keys())
        self.terminals = ["add", "factorial", "prime", "repeat", "and", "print", "NUM", "ID", "$"]

        
        self.parsing_table = {}

    
    # PARSING TABLE GENERATION (UNCHANGED)
    def generate_parsing_table(self):

        for nt in self.non_terminals:
            self.parsing_table[nt] = {}

            for production in self.productions[nt]:
                first_symbol = production[0]

                if first_symbol in self.non_terminals:
                    for terminal in self.first[first_symbol]:
                        self.parsing_table[nt][terminal] = production
                else:
                    self.parsing_table[nt][first_symbol] = production

        return self.parsing_table