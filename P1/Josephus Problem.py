n = int(input())
k = int(input())
index = k-1
people = [i+1 for i in range(n)]

while len(people) != 1:
    print(people[index])
    people.pop(index)
    counter = 1
    while index + k-1 >= len(people) * counter:
        counter += 1
    counter -= 1
    index = index + (k - 1) - len(people) * counter

print(people[0])