class myClass:
    __privateVar = 27


    def __privmath(self):
        print("im inside class myclass")

    def hello(self):
        print("Private variable value:",myClass.__privateVar)

foo = myClass()
foo.hello()
foo.__priMath()