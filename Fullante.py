class Student:
    def __init__(self, name, section, batch, age, grade):
        self.title = name
        self.artist = section
        self.album = batch
        self.duration = age
        self.language = grade

    def __str__(self):
        return f"{self.name} - {self.section}"
