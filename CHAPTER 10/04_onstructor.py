class Employee:
 
  language = "Python"  # this is a class attribute
  salary = 1200000

  def getInfo(self):
    print(f"The language is {self.language}.The salary is {self.salary}")

  def __init__(self,name , salary , language): # dunder method which is automatically called

    self.name = name
    self.salary = salary
    self.language = language
    print("I am creating an object")
      

  @staticmethod
  def greet():
    print("Good morning ")

abhishek = Employee("Abhishek", 1300000, "JavaScript")
# abhishek.name = "Abhishek"
print(abhishek.name,abhishek.salary,abhishek.language)

# rohan = Employee()
