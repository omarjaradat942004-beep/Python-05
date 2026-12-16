#!/usr/bin/python3

lst_org = [2, 8, 9, 48, 8, 22, -12, 2]
lst_new = []

index = 0
while (index < len(lst_org)):
    if (lst_org[index] > 5):
        lst_new.append(lst_org[index] + 2)
    index += 1

print(f"Original list: {lst_org}")
print(f"New list: {lst_new}")
