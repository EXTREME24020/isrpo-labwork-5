def area(a, h): # функция площади треугольника (a - основание, h - высота)
    if a <= 0 or h <= 0: # основание и высота должны быть больше нуля
        raise ValueError("Side and height must be positive") # иначе кидаем ошибку
    return a * h / 2 # посчитанная площадь


def perimeter(a, b, c): # функция периметра треугольника по трем сторонам
    if a <= 0 or b <= 0 or c <= 0: # все стороны должны быть положительными
        raise ValueError("Sides must be positive") # ошибка если есть неположительная сторона
    if a + b <= c or a + c <= b or b + c <= a: # плюс проверка неравенства треугольника
        raise ValueError("Triangle's sides can not be like this") # такого треугольника не бывает
    return a + b + c # посчитанный периметр
