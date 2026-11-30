def area(a): # функция площади квадрата (a - сторона)
    if a <= 0: # сторона не может быть нулевой или отрицательной
        raise ValueError("Side must be positive") # кидаем ошибку если сторона неправильная
    return a * a # посчитанная площадь 


def perimeter(a): # функция периметра квадрата
    if a <= 0: # та же проверка стороны 
        raise ValueError("Side must be strictly positive") # ошибка при плохой стороне
    return 4 * a # посчитанный периметр
