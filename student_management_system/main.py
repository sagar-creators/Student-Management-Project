import json
try:
   with open("students.json","r") as file:
      students = json.load(file)
except FileNotFoundError:
   students = []      

      
while True:

 print("\n===== STUDENT MANAGEMENT SYSTEM=====")
 print("1.ADD Student")
 print("2.View Students")
 print("3.Search Student")
 print("4.Update Student")
 print("5.Delete Student")
 print("6.Exit")

 choice = input("enter your choice: ").strip()
 print("you selected:",choice)

 if choice == "1":
    roll = input("Enter Roll Number:").strip()
    duplicate = False
    for student in students :
       if student["roll"] == roll:
             duplicate= True
             break
    if duplicate:
              print ("Roll Number Already Exist!")
          
    else :
              name = input("Enter Student Name:").strip()
              course = input("Enter Course:").strip()
              if name == "" or course == "":
                 print("Name and Course Cannot Be Empty!")
               
              else:
               student = {
                  "name" : name,
                  "roll" : roll,
                  "course" : course
                    }
               students.append(student)

               with open("students.json","w") as file:
                  json.dump(students,file,indent=4)

               print("Student Added Successfully!")
                    
                 

               
    

    
 elif choice == "2":
    if len(students) == 0:
       print("No Student Found")
    else:
       for student in students:
          print("Name:", student["name"])
          print ("Roll:",student["roll"])
          print ("Course",student["course"])
          print("----------------------")
 elif choice == "3":
    search_roll = input("Enter Roll Number:").strip()
    found = False
    for student in students:
       if student["roll"] == search_roll:
          print("Student Found!")
          print("Name:",student["name"])
          print("Roll",student["roll"])
          print("Course",student["course"])
          found = True
          break
       if found == False:
          print("Student Not Found")
 elif choice == "4":
    update_roll = input("Enter Roll Number: ").strip()
    found = False
    for student in students:
       if student["roll"] == update_roll:
          new_name = input("Enter New Name:").strip()
          new_course = input("Enter New course:").strip()
          student["name"] = new_name
          student["course"] = new_course
          with open("students.json","w") as file:
             json.dump(students,file, indent=4)

          print ("Student Updated Successfully!")
          found = True
          break
    if found == False:
      print("Student Not Found")   

 elif choice == "5":
    delete_roll = input("Enter Roll Number:").strip()
    found = False
    for student in students:
       if student["roll"] == delete_roll:
          students.remove(student)
          with open("students.json","w") as file:
             json.dump(students, file, indent=4)
          print("Student Deleted Successfully!")
          found = True
          break
       if found == False:
        print("Student Not Found")
            
    
 elif choice == "6":
    print("Exit Selected")
    break

else:
    print("Invalid Choice")





