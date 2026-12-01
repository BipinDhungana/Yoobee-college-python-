## taking inputs from userss

persons_weight = float(input("Enter the weight of the person in kg ::"))
persons_height = float(input("Enter the persons height in m :::"))

#formula
bmi = persons_weight / persons_height ** 2

#using conditional statements
if bmi < 18.5:
    bmi_type = 'Underweight !!'
elif 18.5 < bmi < 24.9:
    bmi_type = 'Normal weight !!'
elif 20 < bmi < 29.9:
    bmi_type = ' Overweight !!'
elif bmi > 30:
    bmi_type = ' Obese !!'

print(f"The Bmi type for weight : {persons_weight} and his/her height {persons_height} is {bmi_type} with value of {bmi:.2f}")


