'''class Book:
    count=0
    def __init__(self,title,author,reviews):
        self.title=title
        self.author=author
        self.list_of_reviews=reviews
        Book.count+=1
    def add_review(self,review):
        self.list_of_reviews.append(review)
        Book.count+=1
    @classmethod
    def count_review(cls):
        return cls.count
    def display_review(self):
        for i in self.list_of_reviews:
            print(i)
B=Book("Chakde India","Sharuk Khan",["Good"])
B.add_review("Nice")
print(B.display_review())
print(B.count_review())'''

"""class Student:
    def __init__(self,name,rollno,marks):
        self.__name=name
        self.__rollno=rollno
        self.__marks=marks
    def getter(self):
        return self.__name
    def getter_roll(self):
        return self.__rollno
    def getter_marks(self):
        return self.__marks
    def setter_name(self,name):
        self.__name=name
    def setter_rollno(self,new_roll):
        self.__rollno=new_roll
    def setter_marks(self,marks):
        self.__marks=marks
s1=Student("Vikas",67,100)
print(s1.getter())
s1.setter_rollno(54)
print(s1.getter_roll())"""

'''class Shape:
    def area(self):
        print("Area of Shape")
class Circle(Shape):
    def area(self):
        print("Area of Cirlcle")
class Rectangle(Shape):
    def area(self):
        print("Area of rectangle")
c=Circle()
c.area()'''
'''class Vehicle:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
class Car(Vehicle):
    def add_seat(self,seats):
        self.seats=seats
class Bike(Vehicle):
    def add_engine(self,engine_cc):
        self.engine_cc=engine_cc'''

'''from abc import ABC,abstractmethod

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
class Intern(Employee):
    def calculate_salary(self):
        return 5000
class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return 10000
class Contract_Employee(Employee):
    def calculate_salary(self):
        return 150000
I=Intern()
print(I.calculate_salary())'''

'''class Person:
    def __init__(self,name):
        self.name=name
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __init__(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address

p=Person("Vikas",21,"jalalpur")
print(p.name,p.age)'''


'''class Player:
    player_count=0
    def __init__(self,name,level):
        self.name=name
        self.level=level
        Player.player_count+=1
    @classmethod
    def count(cls):
        return cls.player_count
p1=Player("Vikas",10)
p2=Player("Muskan",20)
print(p1.count())'''

'''class User:
    def __init__(self,sendmsg):
        self.sendmsg=sendmsg
class Message(User):
    def history(self):
        return self.sendmsg
class ChatRoom(User):
    def __init__(self,per):
        self.per=per
    def chat(self):
        if(self.per=="Enter"):
           print("Enter Message to be sent")
           while(True):
                message=input()
                if(message!="exit"):
            
                    message=input()
                    msg1=User(message)
                    
                else:
                    break
        print("ChatRoom Ended")
chat1=ChatRoom("Enter")
chat1.chat()'''''


class Message:
    def __init__(self,sender,content,timestamp=None):
        self.sender=sender
        self.content=content
        self.timestamp=timestamp
    def __str__(self):
        dict={}
        
        return f"{self.sender}:{self.content}"
m1=Message("Vikas","hii",433)
out=m1.__str__()
print(out)

class User:
    def __init__(self,username,chatroom=None):
        self.username=username
        self.chatroom=chatroom
    def join_chatroom(chatroom):
        return "chatroom joined"
    def leave_chatroom():
        return "chatroom leaved"
    def send_message(content):
        return "hello" 
class ChatRoom:
    def __init__(self,name,users,messages):
        self.name=name
        self.users=users
        self.messages=messages
    def add_user(self,user):
        U1=User(self.name)
        print(f'{U1.username} {U1.join_chatroom("chatroom")}')
    def remove_user(self,user):
        


        


        




        
        









        








      
    