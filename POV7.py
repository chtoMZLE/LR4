import random

def gen_random_data():

    while True:
        dic_data_types = {
            'int': random.randint(-1000, 1000),
            'float': round(random.uniform(-100.0, 100.0), 4),
            'char': random.choice('qwertyuiopasdfghjklzxcvbnm/.,;\';:[]{}!@#$%^&*()-+'),
            'bool': random.choice([True, False])
        }

        data_type = random.choice(['int', 'float', 'char', 'bool'])
        generated_data = dic_data_types[data_type]
        yield generated_data


gen = gen_random_data()

for data in gen:
    print(data)
