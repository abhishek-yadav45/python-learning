class Programmer:
  company = "Microsoft"
  def __init__(self ,name , salary , pin):
    self.name = name
    self.salary = salary
    self.pin = pin


p = Programmer("Abhishek",1500000, 273540)
print(p.name, p.salary , p.pin ,p.company)
r = Programmer("Rohan",1500000, 273540)
print(r.name, r.salary , r.pin ,r.company)