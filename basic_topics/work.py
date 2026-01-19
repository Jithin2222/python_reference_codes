

# WORK 1

age = 17
has_permission = False

club_entry = age >= 18 and has_permission == True
print('The Person can enter the club or not : ', club_entry)

entry_request = (age < 18) or (has_permission == True)
print('The person can request the permission for entering the club : ', entry_request)

print("Whether the person can enter the club or not : ", entry_request == True )

