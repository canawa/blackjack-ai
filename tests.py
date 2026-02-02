set = {1,2,3,4}
x = iter(set)
# теперь можно вызывать элементы через next 
result1 = next(x)
result2 = next(x)
result3 = next(x)
print(result1, result2, result3)