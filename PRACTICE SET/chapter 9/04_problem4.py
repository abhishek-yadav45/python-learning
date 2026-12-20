word = "Donkey"

with open("PRACTICE SET/chapter 9/file.txt","r") as f:
  data = f.read()

dataNew = data.replace("Donkey","######")

with open("PRACTICE SET/chapter 9/file.txt","w") as f:
  data = f.write(dataNew)

