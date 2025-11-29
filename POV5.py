class NumberIterator:
    def __init__(self, start, end, step=1):
        self.current = start
        self.end = end
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration

        value = self.current
        self.current += self.step
        return value


print("Числа от 1 до 5:")
for num in NumberIterator(1, 5):
    print(num)

print("\nЧисла от 10 до 20 с шагом 2:")
for num in NumberIterator(10, 20, 2):
    print(num)