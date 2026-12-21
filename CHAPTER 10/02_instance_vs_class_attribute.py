class Employee:
 
  language = "Python"  # this is a class attribute
  salary = 1200000

abhishek = Employee()
 # this is an instance attribute
abhishek.language = "JavaScript"
print(abhishek.language,abhishek.salary)

