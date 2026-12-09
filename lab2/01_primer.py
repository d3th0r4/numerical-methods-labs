from functions import f3
from golden import golden

answer = golden(f3, -2, 2, eps=0.0001)
print("Найденная точка:", answer["x"])
print("Значение функции:", answer["fx"])
print("Интервал:", answer["a"], answer["b"])
print("Число вычислений:", answer["nf"])
print("Остановка:", answer["reason"])
