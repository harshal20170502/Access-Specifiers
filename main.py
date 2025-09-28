"""
This code was developed by S.Harshal
Contact: +91 8667064370
Country: India
Religioun: Hindu
State:Tamil Nadu
District: Namakkal
Taluk: Rasipuram
Muthukalipatti VIP Gokul Nagar
"""

class Parent:
    def __init__(self):
        self.public = "I am Public"
        self._protected = "I am Protected"
        self.__private = "I am Private"
    def access_from_same_class(self):
        print("Inside Parent class: ")
        print(f"Public: {self.public}")
        print(f"Protected: {self._protected}")
        print(f"Private: {self.__private}")

class Child(Parent):
    def access_from_subclass_class(self):
        print("Inside Child class(Subclass): ")
        print(f"Public: {self.public}")
        print(f"Protected: {self._protected}")
        try:
            print(f"Private: {self.__private}") #To Access This command: _Parent
        except AttributeError:
            print("Private: ❌ Cannot Access(AttributeError)")

class Stranger:
    def access_from_other_class(self, obj):
        print("Inside Stranger(Other): ")
        print(f"Public: {obj.public}")
        print(f"Protected: {obj._protected}") #⚠️ Not Recommended #To Access this command: _Parent
        try:
            print(f"Private: {obj.__private}") #To Access this command: _Parent
        except AttributeError:
            print("Private: ❌ Cannot Access(AttributeError)")

p = Parent()
c = Child()
s = Stranger()

print("\n ➡️ Access from SAME class: ")
p.access_from_same_class()

print("\n ➡️ Access from SUBCLASS class: ")
c.access_from_subclass_class()

print("\n ➡️ Access from OTHER class: ")
s.access_from_other_class(p)