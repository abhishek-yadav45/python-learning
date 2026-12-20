words = ["Donkey", "bad", "ganda"]

with open("PRACTICE SET/chapter 9/file.txt","r") as f:
  data = f.read()
for word in words:
 data = data.replace(word,"#"* len(word))

with open("PRACTICE SET/chapter 9/file.txt","w") as f:
  data = f.write(data)

