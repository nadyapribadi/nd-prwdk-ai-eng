import grades_utils

scores = [80, 90, 75]
rata = grades_utils.calc_average(scores)
grade = grades_utils.get_grade(rata)
print("Input:", scores)
print(f"Rata-rata: {rata:.2f}, grade {grade}")
