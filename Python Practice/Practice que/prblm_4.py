word = "Donkey"

with open("Practice que/Donkey.txt","r") as f:
    content=f.read()

contentnew = content.replace(word,"######")

with open("Practice que/Donkey.txt","w") as f:
    f.write(contentnew)
