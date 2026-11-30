from person import Person

class Teacher(Person):
    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)
        self.teacherID = teacherID
        self.__salary = salary
        self.courses = []

        Teacher.teacherCount += 1

    # Salary getter setter

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, setSalary):
        if setSalary<0:
            print("Salary can not be negative")
        else:
            self.__salary = setSalary

    # Add course

    def newCourse(self, newCourse):
        self.courses.append(newCourse)

    # str

    def __str__(self):
        return f"ID: {self.teacherID}\nSalary: {self.__salary}{super().__str__()}"

    # getTeacherCount(cls):

    @classmethod
    def getTeacherCount(cls):
        return cls.teacherCount
    
