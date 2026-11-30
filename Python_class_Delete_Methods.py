class Person:
  def __init__(self, name):
    self.name = name

  def greet(self):
    print("Hello!")

p1 = Person("Emil")

try:
    del Person.greet

    p1.greet()  # This will cause an error

except AttributeError as e:
    print(f"Error: {e}")