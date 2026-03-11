list1 = input("Введите первый список: ").split()
list2 = input("Введите второй список: ").split()
common = set(list1) & set(list2)
print("Общие элементы:", " ".join(common))