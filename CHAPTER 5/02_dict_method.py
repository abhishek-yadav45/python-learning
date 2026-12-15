marks = {
     "Abhishek": 100,
     "Shubham": 56,
     "Rohan": 23
}

# print(marks.items())
# print(marks.keys())
# print(marks.values())
# marks.update({"Abhishek":99, "Dhiraj": 100})
# print(marks)
print(marks.get("Abhishek2")) # prints none
print(marks["Abhishek2"])   # Returns an error


d = {}  # Empty dict