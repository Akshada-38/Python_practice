
class Person:
  def __init__(self, name, age):
    self.name = name
    self.__age = age  # Private property

p1 = Person("Emil", 25)
print(p1.name)

try:    
     print(p1.__age)  # This will raise an AttributeError
except AttributeError as e:
    print(f"Error: {e}")
