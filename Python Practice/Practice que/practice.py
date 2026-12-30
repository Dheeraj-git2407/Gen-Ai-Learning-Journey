with open("Practice que/poem.txt") as f:
    content = f.read()
if ("twinkle" in content):
    print("yes twinkle is present")
else:
    print("twinkle is not present")
