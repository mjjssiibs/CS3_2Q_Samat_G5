class Attendance:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add(self, student):
        self.students.append(student)

    def getByTitle(self, name):
        for student in self.students:
            if song.name.lower() == name.lower():
                return student
        return None

    def getAll(self):
        return self.student

    def removeByTitle(self, name):
        for student in self.students:
            if song.name.lower() == name.lower():
                self.students.remove(student)
                return True
        return False

    def count(self):
        return len(self.student)
