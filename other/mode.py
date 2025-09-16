from array import array

numbers = array('i',[])
n = int(input("Enter total numbers : "))
print(f"Enter {n} numbers")
for i in range(n):
    item = int(input())
    numbers.append(item)

def calculate_mean(numbers):
    return sum(numbers) / len(numbers)

def calculate_median(nums):
    numbers = sorted(nums)
    n=len(numbers)
    if(n % 2 == 1): 
        return numbers[n // 2]
    else:
        mid1 = numbers[n // 2 - 1]
        mid2 = numbers[n // 2]
        return (mid1 + mid2) / 2

mean = calculate_mean(numbers)
median = calculate_median(numbers)
mode = (3 * median ) - (2 * mean)
print(f"Mode using empirical formula = {mode:.2f}")

freq = {}
for num in numbers:
    freq[num] = freq.get(num,0) + 1

mode = max(freq, key=freq.get)
print(f"Mode using frequency count = {mode}")