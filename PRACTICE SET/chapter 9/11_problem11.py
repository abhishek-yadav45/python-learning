with open("PRACTICE SET/chapter 9/old.txt") as f:
  content = f.read()

with open("PRACTICE SET/chapter 9/renamed_by_python.txt", "w") as f:
  f.write(content)