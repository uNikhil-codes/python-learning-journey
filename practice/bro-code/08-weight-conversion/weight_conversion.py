# # PYTHON WEIGHT CONVERTER (my version)

# weight = float(input("Enter the weight in gram : "))
# conversion = input(f"Select the conversion \n1: {weight}g to KiloGram (KG) \n2: {weight}g to MilliGram (MG) \n3: {weight}g to Ton (T) \n ")

# if conversion == "1":
#     print(f"The {weight}g in KG is : {weight/1000}kg" )
# elif conversion == "2":
#     print(f"The {weight}g in MG is : {weight*1000}mg")
# elif conversion == "3":
#     print(f"The {weight}g in Ton is : {weight/1000000}t ")
# else:
#     print("Conversion Invalid !!")

# -------------------------------------------------------------------

# # PYTHON WEIGHT CONVERTER (bro code version)

# weight = float(input("Enter the weight : "))
# unit = input("Kilogram or Ton ? (kg or t) :  ")

# if unit == "kg":
#     weight = weight/1000
#     unit = "Kgs"
#     print(f"The weight is {weight} {unit}")
# elif unit == "t":
#     weight = weight/1000000
#     unit = "Ton"
#     print(f"The weight is {round(weight , 2)} {unit}")
# else:
#     print(f"{unit} was not valid!")

# --------------------------------------------------------------------
