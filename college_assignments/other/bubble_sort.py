from array import array

numbers = array('i',[])
n = int(input("Enter total numbers : "))
print(f"Enter {n} numbers")
for i in range(n):
    item = int(input())
    numbers.append(item)

for i in range(n):
    for j in range(n-1):
        if(numbers[j] > numbers[j+1]):
            temp = numbers[j]
            numbers[j] = numbers[j+1]
            numbers[j+1] = temp

print("Numbers after sort : ")
for i in range(n):
    print(numbers[i])