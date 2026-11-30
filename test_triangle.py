import unittest # библиотека для написания тестов
from triangle import area, perimeter # импортируем тестируемые функции


class TriangleTestCase(unittest.TestCase): # класс с тестами для треугольника
    def test_area_positive(self): # тест площади с обычными числами
        self.assertEqual(area(10, 5), 25) # 10*5/2 = 25

    def test_area_half(self): # тест площади когда результат получается дробный
        self.assertEqual(area(5, 3), 7.5) # 5*3/2 = 7,5

    def test_area_float(self): # тест площади с дробным основанием
        self.assertAlmostEqual(area(2.5, 4), 5.0) # 2,5*4/2 = 5,0

    def test_area_right(self): # тест площади прямоугольного треугольника
        self.assertEqual(area(6, 8), 24) # 6*8/2 = 24

    def test_perimeter_positive(self): # тест периметра обычного треугольника
        self.assertEqual(perimeter(3, 4, 5), 12) # 3+4+5 = 12

    def test_perimeter_equilateral(self): # тест периметра равностороннего треугольника
        self.assertEqual(perimeter(2, 2, 2), 6) # 2+2+2 = 6

    def test_perimeter_scalene(self): # тест периметра разностороннего треугольника
        self.assertEqual(perimeter(3, 5, 7), 15) # 3+5+7 = 15

    def test_perimeter_float(self): # тест периметра с дробными сторонами
        self.assertAlmostEqual(perimeter(1.5, 2.5, 3.0), 7.0) # 1,5 2,5+3,0 = 7,0


if __name__ == "__main__": # запуск тестов только при прямом запуске
    unittest.main()  
