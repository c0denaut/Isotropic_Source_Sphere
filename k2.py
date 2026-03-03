import random
import numpy as np
import matplotlib.pyplot as plt


class Isotropic_Sphere:
    """
    Класс для генерации изотропного излучения из одной точки
    """

    def __init__(self, n):
        """
        Инициализация векторов

        Переменные на вход
        n: количество векторов
        """

        self.n = n
        if n <= 0:
            raise ValueError(f"Неположительное значение количества векторов")


    def vectors(self):
        """
        Генерация изотропно распределенных векторов на сфере.

        Переменные на выход:
        numpy.ndarray: массив векторов размером (n, 3)
        """
        vectors_array_norm = np.zeros((self.n, 3))

        for i in range(self.n):
            r = 1
            phi = 2 * np.pi * random.uniform(0, 1)
            teta = np.arccos(2 * random.uniform(0, 1) - 1)

            x = r * np.sin(teta) * np.cos(phi)
            y = r * np.sin(teta) * np.sin(phi)
            z = r * np.cos(teta)

            vectors_array_norm[i] = np.array([x, y, z])

        return vectors_array_norm

    def plot(self):
        """
        Построение 3D графика векторов на сфере.
        """
        vectors = self.vectors()

        fig = plt.figure(figsize=(10, 8))
        ax = fig.add_subplot(111, projection='3d')

        x = vectors[:, 0]
        y = vectors[:, 1]
        z = vectors[:, 2]

        ax.scatter(x, y, z, c='red', marker='o', alpha=0.6, s=30)

        u = np.linspace(0, 2 * np.pi, 50)
        v = np.linspace(0, np.pi, 50)
        sphere_x = np.outer(np.cos(u), np.sin(v))
        sphere_y = np.outer(np.sin(u), np.sin(v))
        sphere_z = np.outer(np.ones(np.size(u)), np.cos(v))

        ax.plot_wireframe(sphere_x, sphere_y, sphere_z, color='gray', alpha=0.2)

        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.set_title(f'Изотропное распределение {self.n} точек на сфере')

        plt.show()