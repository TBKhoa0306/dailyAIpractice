def rank_students(students : list[tuple[str, float, int]]) -> list[tuple[str, float, int]]:
    """The function is sorted students base on GPA , Age"""
    return sorted(students, key = lambda student: (-student[1], student[2]))

sv = [("An", 3.5, 19), ("Bình", 3.8, 18), ("Chi", 3.8, 17), ("Dũng", 3.2, 20)]
print("Ranked:", rank_students(sv))
print("Original:", sv)