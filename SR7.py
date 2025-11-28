def log_to_file(func):
    def wrapper(*args):
        result = func(*args)
        func_name = func.__name__
        with open("D:/Python/" + func_name + ".txt", "a", encoding="utf-8") as f:
            f.write(f"Название функции: {func_name} | Аргументы = {args} | Результат = {result}\n")

        return result

    return wrapper


@log_to_file
def addition(a, b):
    return a + b


addition(2, 2)
addition(-2, 10)
