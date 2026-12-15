class Employee:

  def __init__(self, name, position):
      self.name = name
      self.position = position

# INSTANCE METHOD
  def get_info(self):
      return f"{self.name} = {self.position}"

# STATIC METHOD
  @staticmethod
  def is_valid_position(position):
      valid_positions = ["Manager", "Cashier", "Cook", "Janitor"]
      return position in valid_positions
employee1 = Employee("Eugene", "Manager")
employee2 = Employee("Squidward", "Cashier")
employee3 = Employee("SpongeBob", "Cook")

print(Employee.is_valid_position("Rocket Scientist"))
print(employee1.get_info()) # Eugene = Manager
print(employee2.get_info()) # Squidward = Cashier
print(employee3.get_info()) # SpongeBob = Cook