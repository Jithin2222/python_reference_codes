

# HYBRID

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def sleep(self, hours):
        print(f"{self.name} sleeps for {hours} hrs at night")

class Employee(Person):
    def work(self, company_name, hours):
        print(f"{self.name} works in {company_name} company for {hours} hrs a day!")

class Students(Person):
    def study(self, course, hours):
        print(f"{self.name} at age {self.age} doing {course} course for {hours} hrs")

class WorkingStudent(Employee, Students):
    def time_management(self, workingHours, studyHours):
        print(f"{self.name} balances {workingHours} hours of work and {studyHours} hours of study on everyday")

student_emp = WorkingStudent('Jithn', 21)
student_emp.sleep(7)
student_emp.time_management(6, 4)
student_emp.work('Google', 6)
student_emp.study('Data Science', 4)






