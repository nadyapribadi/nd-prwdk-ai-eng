from grades import get_grade
from grades.loader import load_scores
from grades.report import report

teks = "80,90,75"
scores = load_scores(teks)
hasil = report(scores)
uji_grade = get_grade(85)
print("Input:", teks)
print("List skor:", scores)
print(hasil)
print("Cek grade 85:", uji_grade)
