def get_result(score):
    if score >= 50:
        return "Pass"
    else:
        return "Needs improvement"


names = []
scores = []

for i in range(3):
    name =input("Enter name for student " + str(i + 1) + ": ")
    score=float(input("enter score for" + name +"0 to 100): "))


    while score < 0 or score > 100:
        print("Invalid score. Please enter a score between 0 and 100.")
        score = float(input("Enter score for " + name + " (0 to 100): "))

    names.append(name)
    scores.append(score)


    print("\nLearner\t\tScore\tResult")
    print("-----------------------------------")

for i in range(3):
    result = get_result(scores[i])
    print(names[i] + "\t\t" + str(scores[i]) + "\t" + result)


    average = sum(scores) / 3
    print("\nClass average:", round(average, 1))


    if average >= 50:
        print("Class average: Pass")
    else:
        print("Class average: Needs improvement")