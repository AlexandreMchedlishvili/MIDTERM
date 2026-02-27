my_list = [1, 2, 3]
my_list[1] = 9
print(my_list)

my_string = "cat"
# my_string[0] = "b"   # this gives an error

new_string = "b" + my_string[1:]
print(new_string)