from array import array

numbers = array('i',[])
n = int(input("Enter total numbers : "))
print(f"Enter {n} numbers")
for i in range(n):
    item = int(input())
    numbers.append(item)

for i in range(n):
    j=i
    while j>0 and numbers[j-1] > numbers[j]:
        temp = numbers[j-1]
        numbers[j-1] = numbers[j]
        numbers[j] = temp
        j = j - 1


print("Numbers after sort : ")
for i in range(n):
    print(numbers[i])