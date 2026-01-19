
# 4-digit code generation

import random
import string

# def verification_code_generator(num):
#     for _ in range(num):
#         code = ''.join(random.choices(string.digits, k=4))
#     yield code

# codes_generator = verification_code_generator(10)

# for code in codes_generator:
#     print(f"Your verification code: {code}")


def generate_save_codes(n, filename = "verification_codes.txt"):
    
    def code_generator(count):
        for i in range(count):
            code = ''.join(random.choices(string.digits, k=6))
            yield f"code {i+1}: {code}\n"

    with open(filename, 'w') as file:
        file.write("RANDOM VERIFICATION CODES\n")
        file.write('=' * 40 +'\n')
        for code_line in code_generator(n):
            file.write(code_line)

    return f"Generated {n} codes in {filename}"

result = generate_save_codes(100, "my_verif_codes.txt")
print(result)



# APPLICATION LEVEL

# 1. Two-Factor Authentication (2FA)
