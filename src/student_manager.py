from student import Student
class StudentManager:
    def __init__(self):
        self.students_dict={2:Student(2,"sudheer",[50,60,70])}
    
    def add_students(self,student):
        self.students_dict[student.student_id]=student
    
    def get_student(self,student_id):
        return self.students_dict[student_id]
    
    def total_students(self):
        return len(self.students_dict)

