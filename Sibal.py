''' Sibal, Mathea Jasiel A.'''
class Attendance:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add(self, student):
        self.students.append(student)

    def getByName(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None

    def getAll(self):
        return self.students

    def removeByName(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True
        return False

    def count(self):
        return len(self.students)
