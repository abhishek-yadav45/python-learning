class Employee:
 
  language = "Python"  # this is a class attribute
  salary = 1200000

  def getInfo(self):
    print(f"The language is {self.language}.The salary is {self.salary}")

  @staticmethod
  def greet():
    print("Good morning ")

abhishek = Employee()
 # this is an instance attribute
abhishek.language = "JavaScript"
print(abhishek.language,abhishek.salary)
abhishek.getInfo()      # both have  same work 
# Employee.getInfo(abhishek)
abhishek.greet()
