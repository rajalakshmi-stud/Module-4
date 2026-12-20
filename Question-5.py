class IOString:
    def get_string(self):
        self.str = input()
    def print_string(self):
        print(self.str.upper())
obj = IOString()
obj.get_string()
obj.print_string()