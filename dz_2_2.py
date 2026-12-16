def  trim_and_repeat(str, offset=0, repetitions=1):
	result = str[offset:] * repetitions
	return result
text = "1234567890"
offset = 3
repetitions = 2
print(trim_and_repeat(text, offset, repetitions))