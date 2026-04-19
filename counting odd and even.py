#odd or even in a list
input_value1=input("enter numbers with space only")
my_list1=list(map(int,input_value1.split()))
list_a = (my_list1)
def count_even_odd(list_a):
    even_count = 0
    odd_count = 0
    for num in list_a:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count
even,odd=count_even_odd(list_a)
print("even numbers",even)
print("odd numbers",odd)
