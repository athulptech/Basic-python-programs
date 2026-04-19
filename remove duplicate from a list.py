#remove duplicates from a list
input_value=input("enter numbers with space only")
my_list=list(map(int,input_value.split()))
total_list = (my_list)
def remove_duplicates_set(lst):
    return list(set(lst))
print("duplicate remove list:", remove_duplicates_set(total_list))
