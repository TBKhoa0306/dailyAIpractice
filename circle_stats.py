import math
def circle_stats(radius: float) -> tuple[float, float]:
    """This function is calculate area and circumference of a circle"""
    if radius <= 0:  
        return 0.0, 0.0
    else:
        cir = round(2 * radius * math.pi, 2)
        area = round(math.pi * radius * radius, 2)
    return cir , area

c1, a1 = circle_stats(5)
c2, a2 = circle_stats(2.5)
c3, a3 = circle_stats(-1)
print(f"r=5 -> C={c1}, S={a1}")
print(f"r=2.5 -> C={c2}, S={a2}")
print(f"r=-1 -> C={c3}, S={a3}")