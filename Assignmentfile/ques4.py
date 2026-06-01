try :
    with open ("Sample1.txt","r")as f:
        content=f.read()
        print(content)
except FileNotFoundError:
    print("File not found")
