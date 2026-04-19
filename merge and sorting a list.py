#merged and sorted list
input_value1=input("enter 1st list value with space only")
my_list1=list(map(int,input_value1.split()))
list_a = (my_list1)
input_value2=input("enter 2nd list value with space only")
my_list2=list(map(int,input_value2.split()))
list_b =(my_list2)
def merge_and_sort(list1, list2):
    merged_list = list1 + list2
    merged_list.sort()
    return merged_list
print("merged and sorted list:",merge_and_sort(list_a,list_b))
