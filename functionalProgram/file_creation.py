
# def generate_file(filename, data_generator):
#     try:
#         with open(filename, 'w') as file:
#             for item in data_generator:
#                 file.write(str(item) + '\n')
#         return f"File {filename} created with generated data"
#     except IOError as e:
#         return False, f"Error creating file: {e}"
#     except Exception as e:
#         return False, f"Unexpected error: {e}"


# def number_generator(num):
#     for i in range(1, num+1):
#         yield f"Line {i}: Data point {i*10}"

# result = generate_file("num_generator.txt", number_generator(100))
# print(result)





