def calc_average(scores):
    jumlah = sum(scores)
    banyak = len(scores)
    rata = jumlah / banyak
    return rata

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"

if __name__ == "__main__":
    nilai_contoh = 85
    grade_contoh = get_grade(nilai_contoh)
    print("Test grade:", nilai_contoh, grade_contoh)
