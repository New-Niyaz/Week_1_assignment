student_list=['Priya', 'Vinoth', 'Jeeva']
for i in student_list:
    print("student name:", i)

def add_student(new_student):
   student_list.append(new_student)
new_student :str = input("Enter new Student name:")
add_student(new_student)
print("newStudent added:", student_list[-1])
for i in student_list:
    print("student list:", i)

def Student_marks( marks:int):
 Marklist=[marks]
marks :int = int(input("Enter marks:"))
print("Added marks:", marks)

def student_subject(subject:str):
 subject_list=[subject]
subject :str = input("Enter Subject name:")
print("Added Subject name:", subject)
def student_report(grade:str):
    if marks <0 or marks >100:
        print("Invalid marks. Please enter a value between 0 and 100.") 
        return;
    if marks >= 90 and marks <= 100:
        print("\n--- Grade A ---")
    elif marks >= 80 and marks < 90:
        print("\n--- Grade B ---")
    elif marks >= 70 and marks < 80:
        print("\n--- Grade C ---")
    else:
        print("\n--- Grade D ---")





