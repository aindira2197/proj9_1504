students = {
    "Ali": [5, 4, 5],
    "Vali": [3, 4, 4],
    "Gul": [5, 5, 5]
}

for name, marks in students.items():
    avg = sum(marks)/len(marks)
    print(name, "->", avg)
