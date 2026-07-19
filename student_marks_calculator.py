#student marks& grade calculator for using python 
name = input("Enter the student name:")
marks_1 = int(input("enter subject mark_1:"))
marks_2 = int(input("enter subject mark_2:"))
marks_3 = int(input("enter subject mark_3:"))
marks_4 = int(input("enter subject mark_4:"))
marks_5 = int(input("enter subject mark_5:"))
def total(mark_1,mark_2,mark_3,mark_4,mark_5):
    marks = mark_1+mark_2+mark_3+mark_4+mark_5
    return marks
def average(marks):
    average = marks/5
    return average 
def grade(average):
    if average >= 90:
       return "A"
    elif average >= 75:
         return "B"   
    elif average >= 40:
         return "C" 
    else:
         return "F"
marks = total(marks_1,marks_2,marks_3,marks_4,marks_5)  
average = average(marks) 
grade = grade(average)
if average >= 40:
    print("Pass")
else:
    print("Fail")         
print("Marks:",marks)  
print("Average:",average)
print("Grade:",grade)
        
        