
# functional programming

# 1. Pure function :

# def new_function(List):

#     new_list = []

#     for item in List:
#         new_list.append(item*2)
#     return new_list

# original_list = [1, 2, 3, 4, 5]
# modified_list = new_function(original_list)

# print(original_list)
# print(modified_list)

# x = 10
# y = x
# x += 10
# print(x, y)

# First class functions:


# def greet(name):
#     return f"Hello {name}!"

# welcome_message = greet
# print(welcome_message("Jithin"))


# admin, student, trainer, guest portal - functions returning

def admin_dashboard():
    return "Access Granted to Admin Dashboard!"

def student_portal():
    return "Access Granted to Student Portal!"

def trainer_panel():
    return "Access Granted to Trainer Panel!"

def guest_page():
    return "Access Granted to Guest Page!"

role_categories = {
    "admin" : admin_dashboard,
    "student" : student_portal,
    "trainer" : trainer_panel,
    "guest" : guest_page
}

def process_user(role):
    access = role_categories.get(role)
    return access()

print(process_user('admin'))
print(process_user('student'))
print(process_user('trainer'))
print(process_user('guest'))

# work - ecommerce application with first class function











