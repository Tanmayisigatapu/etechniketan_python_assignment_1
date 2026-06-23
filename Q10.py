#10. Accept Student Name, Age, City, Course Name, and Marks in 3 Subjects. Calculate Percentage.

name = input("Enter Student Name: ")
age = int(input("Enter Age: "))
city = input("Enter City: ")
course = input("Enter Course Name: ")

sub1 = float(input("Enter Marks in Subject 1: "))
sub2 = float(input("Enter Marks in Subject 2: "))
sub3 = float(input("Enter Marks in Subject 3: "))

total = sub1 + sub2 + sub3
percentage = (total / 300) * 100

print("Student Name:", name)
print("Age:", age)
print("City:", city)
print("Course:", course)
print("Percentage:", percentage)