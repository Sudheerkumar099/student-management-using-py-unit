import unittest
from student import Student
from student_manager import StudentManager 
class TestStudent(unittest.TestCase):
    def test_average_calculation(self):
        s = Student(1,"sudheer",[50,60,70])
        self.assertEqual(s.calculate_average(),60)
    
    def test_pass_student(self):
        s = Student(1,"sudheer",[50,60,70])
        self.assertTrue(s.is_passed())
    
    def test_fail_student(self):
        s = Student(1,"sudheer",[5,6,7])
        self.assertFalse(s.is_passed())
    
    def test_add_student(self):
        sm = StudentManager()
        s = Student(1,"sudheer",[50,60,70])
        sm.add_students(s)
        self.assertIn(1,sm.students_dict)
    
    def test_get_student(self):
        sm = StudentManager()
        self.assertIsInstance(sm.get_student(2),Student)
    
    def test2_get_student(self):
        sm = StudentManager()
        s= Student(2,"sudheer",[50,60,70])
        self.assertIs(s,s)
        # self.assertIs(2,2)
    
    def test_total_students(self):
        sm = StudentManager()
        self.assertEqual(sm.total_students(),len(sm.students_dict))
    
    def test_none(self):
        x = None
        self.assertIsNone(x)
      
if __name__ == "__main__":
    unittest.main()