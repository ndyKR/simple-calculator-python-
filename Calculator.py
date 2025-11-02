print("welcome to Calculator")
print(">>>tutorial() ")
def tutorial():
     print("""
[information]
{Cal}
>>>self = FourCal()
>>>self.setvalue(first, second)
>>>self.add/mul/sub/div()

{MoreCal}
>>>self = MoreFourCal()
>>>self.setvalue(first, second)
>>>self.add/mul/sub/div/pow()

{FacCal}
>>>self = FacCal()
>>>self.setvalue(first)
>>>self.fac()

self is like a, b, c....

{do you want to find easteregg?
please write >>>easteregg()}
""")
def easteregg():
    print("""
it is made by Python Idle!

creator ndy

my discord ndy_philip123
contact by Dm

thank you for playing my python calculator!

...

it is just the end.
          """)
          # i think most people watch this....
class Cal:
    def setvalue(self, first, second):
        self.first = first
        self.second = second
    def add(self):
        result  = self.first + self.second
        return result
    def mul(self):
        result = self.first * self.second
        return result
    def sub(self):
        result = self.first - self.second
        return result
    def div(self):
        if self.second == 0:
            return "infinity"
        else:
            return self.first / self.second
class MoreCal(Cal):
    def pow(self):
        result = self.first ** self.second
        return result
class FacCal:
    def setvalue(self, first):
        self.first = first
    def fac(self):
        result = 1
        for i in range(1, self.first + 1):
           result = result * i
        return result
def admin():
    while True:
        password = input("please write password: ")
        if password == "ndy":
            print("Access granted.")
            break
        else:
            print("Wrong password!!!!!")
