def add_two_numbers() -> int:
    sum = 0
    
    str = input()
    string_list = str.split(",")

    for s in string_list:
        sum += int(s)

    return sum




# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
