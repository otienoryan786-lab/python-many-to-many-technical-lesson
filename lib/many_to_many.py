from typing import ClassVar


class Student:
    all: ClassVar[list] = []
    def __init__(self, name, email):
        self.name = name
        self.email = email
        Student.all.append(self)
    def courses(self):
        return [schedule.course for schedule in Schedule.all if schedule.student == self]
    def caclulate_gpa(self):
        grades = [schedule.grade for schedule in Schedule.all if schedule.student == self]
        return sum(grades)/len(grades)    

class Course:
    all: ClassVar[list] = []
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        Course.all.append(self)
    def students(self):
        return [schedule.student for schedule in Schedule.all if schedule.course == self]
        
class InvalidStudentError(TypeError):
    """Raised when a schedule student is not a Student instance."""


class Schedule:
    all: ClassVar[list] = []
    def __init__(self, student, course, grade):
        self.student = student
        self.course = course
        self.grade = grade
        Schedule.all.append(self)
        
    @property
    def student(self):
        return self._student
    
    @student.setter
    def student(self, value):
        if not isinstance(value, Student):
            raise InvalidStudentError("student must be a Student instance")
        self._course = value
        