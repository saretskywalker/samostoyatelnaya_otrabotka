number = input("Введите число ")
numerical_root = 11
numerical_root_str = number
while numerical_root >= 10:
    numerical_root = 0
    for i in numerical_root_str:
        numerical_root += int(i)
    numerical_root_str = str(numerical_root)
print(numerical_root)
