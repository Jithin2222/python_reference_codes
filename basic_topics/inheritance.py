
# Single inheritance

# class User:
#     def login(self):
#         print('User loggedin!')

# class Influencer(User):
#     def post_reel(self):
#         print("Influencer posted a new reel!...")


# influencer = Influencer()
# influencer.login()
# influencer.post_reel()

# create a class for employee and print name and id in a func , deveolper - class, work - func, inheritancce - employe

class EmployeeOne:
    def emp_details(self, name, id, sector):
        print(f"Name : {name}")
        print(f"ID : {id}")
        print(f"Sector : {sector}\n")

class EmployeeTwo:
    def emp_details(self, name, id, sector):
        print(f"Name : {name}")
        print(f"ID : {id}")
        print(f"Sector : {sector}\n")

class EmployeeThree:
    def emp_details(self, name, id, sector):
        print(f"Name : {name}")
        print(f"ID : {id}")
        print(f"Sector : {sector}\n")

class Developer(EmployeeOne, EmployeeTwo, EmployeeThree):
    def work_details(self, title, strength):
        print("\n______DETAILS______ \n")
        print(f"Project Title : {title}")
        print(f"TEAM MEMBER ASSIGNED : {strength} \n")

team_details = Developer()
team_details.work_details('LMS', 3)
team_details.emp_details('Jithin', 1236, 'Frontend')
team_details.emp_details('Amalnath', 5431, 'Backend')
team_details.emp_details('Sooryadev', 8942, 'DataBase')







