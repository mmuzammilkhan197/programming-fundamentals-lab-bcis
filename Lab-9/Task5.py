marks = [70, 85, 90, 60, 85, 75]

marks.sort()
print("Ascending:", marks)

marks.sort(reverse=True)
print("Descending:", marks)

print("Count of 85:", marks.count(85))
print("Index of 75:", marks.index(75))
