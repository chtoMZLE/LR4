import random

def gen_function(start, end, count):
    generated_count = 0
    while generated_count < count:
        yield random.randint(start, end)
        generated_count += 1


print("Введите начало диапазона: ", end='')
input_start = int(input())
print("Введите конец диапазона: ", end='')
input_end = int(input())
print("Введите количество чисел, которые надо сгенерировать: ", end='')
input_count = int(input())

gen = gen_function(input_start, input_end, input_count)

for num in gen:
    print(num)