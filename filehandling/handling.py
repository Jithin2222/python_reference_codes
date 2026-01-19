
# data = open("new_file.txt","w")  # write mode
# data.write("hello wlecome")  # write data to the file
# print(data)  # print the file object
# print(data.name)  # print the name of the file
# print(data.mode)  # print the mode of the file
# data.close()  # close the file


# data = open("new_file.txt","r") # read mode
# print(data.read())  # read the data from the file
# data.close()  


# data = open("new_file.txt","a")  # append mode
# data.write("\npython lang")  # append data to the file
# data.close()   
# print(data)


# data = open("new_file.txt","r")  # read mode
# print(data.read())  # read the data from the file
# data.close()

# # using 
# # tell - for getting the current position
# # seek - to start from specific position

# with open("new_file.txt","r") as f:
#     print("current position",f.tell())
#     f.read(5)
#     print("After 5 characters",f.tell())
#     f.seek(0) # reset to 0
#     print("After seek",f.tell())
#     print(f.read())
#     f.seek(4) # read from 4th position onwards
#     print("After seek 4",f.tell())
#     print(f.read())

# with open("wallpaper.jpg","rb") as file:
#     file_read = file.read()
#     # print(file_read)

# with open("wallpaper_copy.jpg","wb") as write_file:
#     write_file.write(file_read)
#     print(write_file)


with open("wallpaper.jpg","rb") as read_file :
    with open("wallpaper_copy.jpg","wb") as write_file:
        write_file.write(read_file.read())
        print(f"Copied {read_file} to {write_file}")


# import os
# file_path = "new_file.txt"
# if os.path.exists(file_path):
#     os.remove(file_path)
#     print(f"the file {file_path} removed from the system successfully!")
# else:
#     print(f"The {file_path} doesn't exists!")



