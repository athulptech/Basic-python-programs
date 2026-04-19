#to find sum of a list
input_value=input("enter numbers with space only")
my_list=list(map(int,input_value.split()))
total_list = (my_list)
def sum_of_list(numbers):
    return sum(numbers)
print("largest number:", sum_of_list(total_list))
