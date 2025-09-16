from array import array

numbers = array('i',[])
n = int(input("Enter total numbers : "))
print(f"Enter {n} numbers")
for i in range(n):
    item = int(input())
    numbers.append(item)

def calculate_mean(numbers):
    return sum(numbers) / len(numbers)

print("Mean = ",calculate_mean(numbers))

