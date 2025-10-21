from functools import reduce

class StudentGradeManager:
    def __init__(self):
        self.students = []
    
    def calculate_average(self, *args):
        """Calculate average score from multiple subject marks"""
        if not args:
            return 0
        return sum(args) / len(args)
    
    def convert_to_grade(self, score):
        """Convert numerical score to letter grade using lambda"""
        grade_map = lambda x: "A" if x >= 90 else "B" if x >= 80 else "C" if x >= 70 else "F"
        return grade_map(score)
    
    def add_student(self, **kwargs):
        """Add student details dynamically using **kwargs"""
        student_data = kwargs.copy()
        
        # Calculate average if marks are provided
        if 'marks' in student_data:
            marks = student_data['marks']
            student_data['average_score'] = self.calculate_average(*marks)
            student_data['grade'] = self.convert_to_grade(student_data['average_score'])
            del student_data['marks']  # Remove marks after processing
        
        self.students.append(student_data)
        return student_data
    
    def get_passing_students(self):
        """Filter students who passed (grade is not 'F')"""
        passed_students = list(filter(lambda s: s.get('grade', 'F') != 'F', self.students))
        return [student['name'] for student in passed_students]
    
    def get_highest_score(self):
        """Find the highest score among all students using reduce"""
        if not self.students:
            return 0
        
        # Extract all average scores
        scores = [student.get('average_score', 0) for student in self.students]
        
        # Use reduce to find maximum score
        highest = reduce(lambda x, y: x if x > y else y, scores)
        return highest
    
    def display_student_details(self, n=None, current=0):
        """Recursively print the first n students' details"""
        if n is None:
            n = len(self.students)
        
        # Base case: no more students to display or reached limit
        if current >= len(self.students) or current >= n:
            return
        
        # Display current student
        student = self.students[current]
        print(f"Student: {student.get('name', 'N/A')}, "
              f"Age: {student.get('age', 'N/A')}, "
              f"Average Score: {student.get('average_score', 0):.1f}, "
              f"Grade: {student.get('grade', 'F')}")
        
        # Recursive call for next student
        self.display_student_details(n, current + 1)
    
    def get_all_grades(self):
        """Use map to convert all scores to grades"""
        scores = [student.get('average_score', 0) for student in self.students]
        grades = list(map(self.convert_to_grade, scores))
        return grades
    
    def get_student_statistics(self):
        """Display comprehensive statistics"""
        if not self.students:
            print("No students in the system.")
            return
        
        print("\n" + "="*50)
        print("STUDENT GRADE MANAGEMENT SYSTEM - STATISTICS")
        print("="*50)
        
        # Display all students recursively
        print("\nAll Students:")
        print("-" * 40)
        self.display_student_details()
        
        # Passing students
        passed = self.get_passing_students()
        print(f"\nPassed Students: {passed}")
        
        # Highest score
        highest_score = self.get_highest_score()
        print(f"Highest Score: {highest_score}")
        
        # Grade distribution using map
        grades = self.get_all_grades()
        grade_count = {
            'A': grades.count('A'),
            'B': grades.count('B'),
            'C': grades.count('C'),
            'F': grades.count('F')
        }
        print(f"\nGrade Distribution: {grade_count}")
        
        # Class average using reduce
        scores = [student.get('average_score', 0) for student in self.students]
        class_average = reduce(lambda x, y: x + y, scores) / len(scores) if scores else 0
        print(f"Class Average: {class_average:.2f}")

# Alternative functional approach without class
def calculate_average(*args):
    """Standalone function to calculate average"""
    return sum(args) / len(args) if args else 0

def marks_to_grades_map(marks_list):
    """Use map with lambda to convert marks to grades"""
    grade_converter = lambda score: "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "F"
    return list(map(grade_converter, marks_list))

def filter_passing_students(students_data):
    """Filter students who passed"""
    return list(filter(lambda s: s['grade'] != 'F', students_data))

def find_highest_score_recursive(scores, index=0, highest=0):
    """Recursively find highest score"""
    if index >= len(scores):
        return highest
    current_score = scores[index]
    new_highest = current_score if current_score > highest else highest
    return find_highest_score_recursive(scores, index + 1, new_highest)

# Demonstration
def main():
    # Using the class-based approach
    print("STUDENT GRADE MANAGEMENT SYSTEM")
    print("=" * 40)
    
    manager = StudentGradeManager()
    
    # Add students using **kwargs
    manager.add_student(name="John", age=16, marks=[85, 90, 80, 88])
    manager.add_student(name="Emily", age=17, marks=[92, 95, 88, 90])
    manager.add_student(name="Michael", age=16, marks=[65, 70, 68, 72])
    manager.add_student(name="Sarah", age=17, marks=[78, 82, 85, 80])
    manager.add_student(name="David", age=16, marks=[55, 60, 58, 62])
    
    # Display statistics
    manager.get_student_statistics()
    
    # Demonstrate recursive display with limit
    print("\n" + "="*40)
    print("FIRST 3 STUDENTS (Recursive Display):")
    print("="*40)
    manager.display_student_details(3)
    
    # Demonstrate functional approach
    print("\n" + "="*40)
    print("FUNCTIONAL APPROACH DEMONSTRATION")
    print("="*40)
    
    # Sample data for functional approach
    student_marks = [85, 92, 65, 78, 55]
    student_names = ["John", "Emily", "Michael", "Sarah", "David"]
    
    # Use map to convert marks to grades
    grades = marks_to_grades_map(student_marks)
    print(f"Marks: {student_marks}")
    print(f"Grades: {grades}")
    
    # Create student data for filtering
    students_data = [
        {'name': name, 'grade': grade, 'average_score': score}
        for name, grade, score in zip(student_names, grades, student_marks)
    ]
    
    # Filter passing students
    passing_students = filter_passing_students(students_data)
    passing_names = [student['name'] for student in passing_students]
    print(f"Passing Students (Functional): {passing_names}")
    
    # Find highest score recursively
    highest_score = find_highest_score_recursive(student_marks)
    print(f"Highest Score (Recursive): {highest_score}")

if __name__ == "__main__":
    main()