scores = []
for i in range(5):
    score = float(input(f"Enter quiz score {i + 1}: "))
    scores.append(score)

scores.sort()

lowest = scores[0]
highest = scores[-1]
average = round(sum(scores) / len(scores), 1)

print("Sorted scores:", scores)
print("Highest score:", highest)
print("Lowest score:", lowest)
print("Average:", average)
