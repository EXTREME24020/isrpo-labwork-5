import unittest # стандартная библиотека для написания тестов
from square import area, perimeter # импортируем функции из файла square


class SquareTestCase(unittest.TestCase): # класс тестов (наследуется от TestCase как требует unittest)
    def test_area_positive(self): # тест площади с обычным положительным числом
        self.assertEqual(area(5), 25) # 5^2 = 25 (сравниваем с результатом функции)

    def test_area_one(self): # тест площади со стороной равной единице
        self.assertEqual(area(1), 1) # 1^2 = 1

    def test_area_float(self): # тест площади с дробной стороной
        self.assertAlmostEqual(area(2.5), 6.25) # 2,5^2 = 6,25 (для дробных ~почти равно)

    def test_area_large(self): # тест площади с большим числом
        self.assertEqual(area(10), 100) # 10^2 = 100

    def test_perimeter_positive(self): # тест периметра с обычным числом
        self.assertEqual(perimeter(5), 20) # 4*5 = 20

    def test_perimeter_float(self): # тест периметра с дробным числом
        self.assertAlmostEqual(perimeter(1.5), 6.0) # 4*1,5 = 6,0

    def test_perimeter_large(self): # тест периметра с большим числом
        self.assertEqual(perimeter(10), 40) # 4*10 = 40


if __name__ == "__main__": # чтобы тесты запускались только при прямом запуске файла запускаем все тесты из класса
    unittest.main() 
