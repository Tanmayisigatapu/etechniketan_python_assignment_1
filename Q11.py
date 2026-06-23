#11. Create a list named subjects containing Python, SQL, Excel, Tableau and perform the operations.

subjects = ["Python", "SQL", "Excel", "Tableau"]

# a. Display complete list
print("Complete List:", subjects)

# b. Display first and last subject
print("First Subject:", subjects[0])
print("Last Subject:", subjects[-1])

# c. Add a new subject between Python and SQL
subjects.insert(1, "Power BI")
print("After Insertion:", subjects)

# d. Delete Excel
subjects.remove("Excel")
print("After Deletion:", subjects)

# e. Copy the list
new_list = subjects.copy()
print("Copied List:", new_list)

# f. Sort the new list
new_list.sort()
print("Sorted List:", new_list)

# g. Check if Excel is present
print("Excel Present:", "Excel" in subjects)