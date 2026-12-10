from grades_utils import calc_average, get_grade

scores = [80, 90, 75]
rata = calc_average(scores)
grade = get_grade(rata)
print("Input:", scores)
print(f"Rata-rata: {rata:.2f}, grade {grade}")
