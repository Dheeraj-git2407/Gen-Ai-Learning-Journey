'''WAP to open three files 1.txt,2.txt,3.txt if any of the files are not present , amessage without exiting the program must be printed prompting the same '''
try:
    with open("1.txt","r") as f:
        print(f.read)
except Exception as e:
    print("file not available")
try:
    with open("2.txt","r") as f:
        print(f.read)
except Exception as e :
    print("this file is also not available")
try:
    with open("3.txt","r") as f:
        print(f.read)
except Exception as e:
    print("3rd file also not available ")


print("Byee byee!!!!")
