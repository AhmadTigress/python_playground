student_marks = {
    "jenny" : 92,
    "Harry" : 78,
    "Dimpy" : 56,
    "Rahul" : 41,
    "Aniket" : 99,
    "Prem" : 34
}

student_grade = {}
for student in student_marks:
    marks = student_marks[student]
    if marks >= 91:
        #grade=A+
        student_grade[student]='A+'
    elif marks >= 81:
        #grade=A
        student_grade[student]='A+'
    elif marks >= 71:
        #grade=B+
        student_grade[student]='A+'
    elif marks >= 61:
        #grade=B
        student_grade[student]='B'        
    elif marks >= 51:
        #grade=C
        student_grade[student]='C'
    else:
        #grade=D
        student_grade[student]='D'
        
print(student_grade)        