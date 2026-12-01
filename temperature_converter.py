entered_temperature = input("Enter the temperature ::")

if entered_temperature.startswith("F"):
    temperature = float(entered_temperature[1:])
    celsius = (5/9) * (temperature -32)
    print(f"The centrigrade scale is : {celsius:.2f}" )
    
elif entered_temperature.startswith("C"):  
    temperature = float(entered_temperature[1:])
    fahereniet = (9/5)*temperature +32
    print(f"The fahrenheit converted value is {fahereniet:.2f}" )
else:
    print("Invalid Input please input values with capital letters F and C!!")
