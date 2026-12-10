def load_scores(teks):
    bagian = teks.split(",")
    scores = []
    for item in bagian:
        angka = float(item)
        scores.append(angka)
    return scores
