from .calculator import calc_average, get_grade

def report(scores):
    rata = calc_average(scores)
    grade = get_grade(rata)
    hasil = f"Rata-rata: {rata:.2f}, grade {grade}"
    return hasil
