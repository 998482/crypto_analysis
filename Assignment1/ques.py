sub=[
    ("Vikas","Computer Science"),
    ("Harsh","Mathematics"),
    ("Kamlesh","Physics"),
    ("Aditya","Chemistry"),
    ("Rohit","Mathematics"),
    ("Suresh","Computer Science"),
    ("Rakesh","Physics"),
    ("Vikas","Mathematics"),
    ("Harsh","Physics"),
]
s=set()
for val in sub:
    print(val[1])
    s.add(val[1])
s1=set()
print(s)
for ke, val in sub:
    print(ke,val)
    s1.add(val)
print(s1)
for val in sub:
    if val[1]=="Physics":
        print(val[0])
student={}
for name,subject in sub:
    if student.get(name)==None:
        student.update({name:set()})
        student[name].add(subject)

    else:
        student[name].add(subject)

print(student)

