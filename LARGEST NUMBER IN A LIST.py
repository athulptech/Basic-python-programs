input_value=input("enter numbers with space only")
my_list=list(map(int,input_value.split()))
total_list = (my_list)
def find_largest_element(lst):
    largest = lst[0]
    for item in lst[1:]:
        if item > largest:
            largest = item
    return largest
print("largest number:", find_largest_element(total_list))
