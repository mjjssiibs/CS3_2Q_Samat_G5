''' Fullante, Philip Excailbur P. '''
class Student:
    def __init__(self, name, section, batch, age, grade):
        self.name = name
        self.section = section
        self.batch = batch
        self.age = age
        self.grade = grade

    def __str__(self):
        return f"{self.name} - {self.section}"
