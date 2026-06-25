"""
Create a Student class that:

Stores student name and marks.
Calculates average marks.
Determines grade (A, B, C, etc.).

"""

# class
class Student:

    def __init__(self, student_name, marks):
        self.username = student_name
        self.marks = marks

    def average_marks(self):
        return sum(self.marks) / len(self.marks)
    
    def mean_grade(self):
        average = self.average_marks()

        avg = int(average)
        # if-else
        if avg >= 90:
            print("Your mean Grade is A")
        elif avg >= 80:
            print("Your mean grade is B")
        elif avg >= 70:
            print("Your mean grade is C")
        elif avg >= 60:
            print("Your mean grade is D")
        else:
            print("Invalid entry")

    def show_student_info(self):
        print(f"Student name is {self.username}")
        print(f"Marks: {self.marks}")
        print(f"Average score is {self.average_marks():.5f}")
        print(f"Mean grade is {self.mean_grade()}")
    

joseph = Student("Joseph", [56, 67, 89, 99])

joseph.show_student_info()
