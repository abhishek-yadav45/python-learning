class Employee:
 
  language = "Py"  # this is a class attribute
  salary = 1200000

abhishek = Employee()
abhishek.name = "Abhishek"  # this is an instance attribute
print(abhishek.name,abhishek.language,abhishek.salary)

sohan = Employee()
sohan.name = "Sohan"
print(sohan.name, sohan.salary ,sohan.language)



# Here name is instance attribute and salary and language  are class attributes as they directly belong to the class