class SymbolTable:

    def __init__(self):
        self.table = {}

    def add(self, name, value, datatype="int"):
        self.table[name] = {
            "type": datatype,
            "value": value
        }

    def lookup(self, name):
        return self.table.get(name, None)

    def get_all(self):
        return self.table
