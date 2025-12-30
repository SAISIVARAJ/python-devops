class Parent:
    def say_hello(self):
        return "Hello from Parent class"

class Child(Parent):
    def say_hi(self):
        return "Hi from Child class"

if __name__ == "__main__":
    obj = Child()
    print(obj.say_hello())
    print(obj.say_hi())