import random

random_numbers = []
for i in range(10):
    random_numbers.append(random.randint(1,100))

for i in range(len(random_numbers)):

    if random_numbers[i] > 80:
        random_numbers[i] = -random_numbers[i]

    elif random_numbers[i] < 40:
        n = random_numbers[i]
        random_numbers[i] = n // 10 + n % 10

print(random_numbers)



