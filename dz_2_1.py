def sum_distance(first, second):
	result = 0
	if first > second:
		first, second = second, first
	for number in range(first, second + 1):
		result += number
	return result
number_1 = int(input())
number_2 = int(input())
print(sum_distance(number_1, number_2))