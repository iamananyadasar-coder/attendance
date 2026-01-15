classes_held=int(input("classes_held:"))
classes_attended=int(input("classes_attended:"))
percentage=(classes_held/classes_attended)*100
print("percentage= ",percentage)
if percentage >=75:
    print("Eligible")
else:
    print("Not Eligible") 