with open("PRACTICE SET/chapter 9/this.txt") as f:
  content = f.read()

with open("PRACTICE SET/chapter 9/this_copy.txt","w") as f:
  content = f.write(content)
 