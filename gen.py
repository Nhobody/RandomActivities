

class Student:

    count = 0
    tatal_gpa = 0

    def __init__(self,name,gpa):

        self.name = name
        self.gpa = gpa
        Student.count += 1

    #Instance method
    def get_Info(self):
        return f"{self.name} {self.gpa}"

    @classmethod
    def get_Count(cls):
        return f"Total # of students: {cls.count}"
    




student1 = Student("Jims", 2.25)
student1 = Student("Jims", 2.25)
student1 = Student("Jims", 2.25)
student1 = Student("Jims", 2.25)

print(student1.get_Count())

print(student1.get_Info())


        
    
