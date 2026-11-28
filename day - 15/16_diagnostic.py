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
def get_count(pair):
    return pair[1]
text = "To be, or not to be, that is the question."
text = text.lower()
text = text.replace(",", "")
text = text .replace(".", "")
words = text.split()
words_dict = {}
for word in words:
    words_dict[word] = words_dict.get(word, 0) + 1
sorted_words = sorted(words_dict.items(), key = get_count, reverse = True)
top3 = sorted_words[:3]
for word, count in top3:
    print(f"{word}: {count}")