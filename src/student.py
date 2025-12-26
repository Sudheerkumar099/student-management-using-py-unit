class Student:
    def __init__(self,student_id,name,marks):
        self.student_id = student_id
        self.marks = marks
    
    def calculate_average(self):
        return sum(self.marks)/len(self.marks)
    
    def is_passed(self):
        return self.calculate_average() > 35