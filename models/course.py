from dataclasses import dataclass, field

@dataclass
class Course:
    courseID: str
    title: str
    teacher: object
    students: list = field(default_factory = list)

    def addCourse(self, student):
        if student not in self.students:
            self.students.append(student)
        else:
            print("We already have this student")

    def removeStudent(self, student):
        if student not in self.students:
            print("No such student exists")
        else:
            self.students.remove(student)

    def __len__(self):
        return len(self.students)