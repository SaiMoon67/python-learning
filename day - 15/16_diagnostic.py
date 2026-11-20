def is_palindrome(s):
    s = s.lower()
    s = s.replace(" ", "")
    return s == s[::-1]

result = is_palindrome("шалаш")
print(result)
try:
    answer = input("Введите числа через пробел: ").split()
    nums = []
    for num in answer:
        nums.append(float(num))

    s = sum(nums)
    num_max = nums[0]
    for m in nums:
        if m > num_max:
            num_max = m
    long = len(nums)
    average = s / long
    print(f"Сумма: {s}, максимум: {num_max}, среднее: {average}")
except ValueError:
    print("Введите корректное число(а)!")

text = "to, be, or, not, to, be."
words = text.replace(" ,", " ")
words = text.split()
words = words.lower()
counts = {}
for word in counts:
    counts[word] = counts.get(word, 0) + 1

print(counts)

