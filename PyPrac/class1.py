class student:
    def __init__(self,name,age,rollno):
        self.name=name
        self.age=age
        self.rollno=rollno

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Rollno:",self.rollno)

student1=student("John",20,101)
student1.display()