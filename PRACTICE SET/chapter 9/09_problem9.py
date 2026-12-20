with open("PRACTICE SET/chapter 9/this.txt") as f:
  content1 = f.read()

with open("PRACTICE SET/chapter 9/this_copy.txt") as f:
  content2 = f.read()

if(content1 == content2):
  print(" yes these files are identical")
else:
  print("No these files are identical")