class cale:
    def setvalues (self):
        self.a = int(input())
        self.b = int(input())
    def add (self):
        print("Result: ", self.a + self.b)
    def mul (self):
        print("Result: ", self.a * self.b)
Obj = cale()
Obj.setvalues()
while True:
    choice = int(input())
    if choice == 1:
        Obj.add()
    elif choice == 2:
        Obj.mul()
    elif choice == 0:
        print("Exiting!")
        break
    else:
        print("Invalid choice")