import json
import os

#student class
class Student:
  def __init__(self,student_id,name,age,course):
    self.student_id=student_id
    self.name=name
    self.age=age
    self.course=course
  def to_dict(self):
    return{
      "student_id":self.student_id,
      "name":self.name,
      "age":self.age,
      "course":self.course
    }

#studentmanagement class
class StudentManagement:
  def __init__(self,filename="students.json"):
    self.filename=filename
    self.students=[]
    self.load_data()
  
  #load data from json file
  def load_data(self):
    try:
      if os.path.exists(self.filename):
        with open(self.filename,'r') as file:
          data=json.load(file)

          #convert json data into student objects
          for i in data:
            student=Student(
              i['student_id'],
              i['name'],
              i['age'],
              i['course']

            )

          self.students.append(student)
    except FileNotFoundError:
      print("File not found. New file will be created.")
    except Exception as e:
      print("Error:",e)

  #dave data into json file
  def save_data(self):
    try:
      data=[]

      #convert each student object into dictionary
      for student in self.students:
        data.append(student.to_dict())
      with open(self.filename,'w') as file:
        json.dump(data,file,indent=4)
      print("Data saved successfully.")
    except Exception as e:
      print("Error:",e)

  #add student
  def add_student(self):
    try:
      student_id=input("Enter student ID:")
      name=input("Enter Student Name:")
      age=int(input("Enter Student Age:"))
      course=input("Enter course Name:")

      #check duplicate student Id
      for student in self.students:
        if student.student_id==student_id:
          print("student id already exists")
      new_student=Student(student_id,name,age,course)
      self.students.append(new_student)
      print("student added successfully")
    except Exception as e:
        print("Error:",e)

  #Display all students
  def display_students(self):
    if len(self.students)==0:
      print("No students found.")
      return
    print("___student List__")
    for student in self.students:
      print(f"Id: {student.student_id}, Name:{student.name}, Age:{student.age}, Course:{student.course}")
  
  #search by student id
  def search_student(self):
    student_id=input("Enter student Id to search:")

    for student in self.students:
      if student.student_id==student_id:
        print(f"Id:{student.student_id},Name:{student.name}, Age:{student.age}, Course:{student.course}")
        return
      else:
        print("student data not found.")
      
    #Edit student details
  def edit_student(self):
    student_id=input("Enter student ID to edit:")
    for student in self.students:
      if student.student_id==student_id:
        student.name=input("Enter new name:")
        student.age=int(input("Enter new age:"))
        student.course=input("Enter new course:")
        print("student updated successfully.")
        return
      
    print("student data not found.")
    
    #Delete student
  def delete_student(self):
    student_id=input("Enter student Id")
    for student in self.students:
      if student.student_id==student_id:
        self.students.remove(student)
        print("student deleted successfully.")
        return
      else:
        print("student data not found.")
    
    #main function
def main():
  system=StudentManagement()
  while True:
    print("___student management system___")
    print("1.Add student")
    print("2.edit student")
    print("3.Delete student")
    print("4.search student")
    print("5.Display all students")
    print("6.save data to file")
    print("7.exit")
        
    choice=int(input("Enter your choice:"))
        
    if choice==1:
      system.add_student()
    elif choice==2:
      system.edit_student()
    elif choice==3:
      system.delete_student()
    elif choice==4:
      system.search_student()
    elif choice==5:
      system.display_students()
    elif choice==6:
      system.save_data()
    elif choice==7:
      system.save_data()
      print("program closed")
      break
    else:
      print("Invalid choice,choose between 1 to 7")

if __name__=="__main__":
  main()
        

        

        