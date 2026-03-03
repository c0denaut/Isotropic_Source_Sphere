from k2 import Isotropic_Sphere

while True:
    try:
        n = int(input("Введите количество точек: "))
        method = Isotropic_Sphere(n)
        break
    except ValueError as e:
        print(f"Ошибка: {e}")
        print("Пожалуйста, попробуйте снова.\n")

method.plot()