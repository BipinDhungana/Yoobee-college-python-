## taking students inputs for grade classifier

user_input = input("Enter the scores in format [score1, score2, score3] ::")

# Convert into list
## breaking into lists
scores = user_input.split()

for eachscore in scores: 
    score = float(eachscore)
    if score >= 90:
        grade = "Grade A !"
    elif 80 < score < 89:
        grade = " Grade B !"
    elif 70 < score < 79:
        grade = " Grade C !"
    elif 60 < score < 69:
        grade = " Grade D !"
    else:
        grade = " Grade F !"
    ## to print for each score
    print(f"The grade scored : {score} and grade is: {grade}")

