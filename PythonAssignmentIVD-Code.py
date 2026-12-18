# Data Steward course Module 2.5 Programming with Python
#Python Assignment by Isolde van Dorst, created 4.12.2026, last modified 16.12.2026

import csv
import numpy
import random
import sys
import matplotlib.pyplot as plt

print("Hello! Let's figure out what fun drink to drink next!")

labels = numpy.genfromtxt("PythonAssignmentIVD-Data.txt", usecols=[0,3], dtype=str, skip_header=1, delimiter=',')
# 0 = Name, 3 = Favourite drink
data = numpy.genfromtxt("PythonAssignmentIVD-Data.txt", usecols=[1,2,4], dtype=int, skip_header=1, delimiter=',')
# 1 = Sleepiness level, 2 = Caffeine limit, 4 = Drinks had
#print(labels) # to check the data is being read correctly, doesn't need to be on for the final version of the program
#print(data) # to check the data is being read correctly, doesn't need to be on for the final version of the program

CaffeinatedDrinksList=["BlackCoffee", "Cappuccino", "Macchiato", "BlackTea", "RedBull"]
DecafDrinksList=["Water", "GreenTea", "HotChocolate", "SodaWater", "OrangeJuice", "AppleJuice", "Milk", "MulledWine"]

# Function to save the updated data back to the file after a drink has been recommended and consumed.
def savePersonData(filename, row, SleepinessLevel, CaffeineLimit, DrinksHad):
    with open(filename, "r", newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))

    personRow = row + 1  # Skip the header
    rows[personRow][1] = int(SleepinessLevel)
    rows[personRow][2] = int(CaffeineLimit)
    rows[personRow][4] = int(DrinksHad)

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(rows)
# (Please note: This function was AI generated/modified.)

print("These are the people included in the data:")
for Person in labels[:,0]:
    print(Person)

#Create a plot to show how many drinks everyone has already had so far.
print("These are the number of drinks everyone has had today:")
namesplot = labels[:,0]
drinkshadplot = data[:,2]

plt.bar(namesplot, drinkshadplot)
plt.xlabel("Names")
plt.ylabel("Drinks had today")
plt.title("Drinks had today by person")
plt.grid()
plt.show()

print("Who is in need of a beverage recommendation?")
Answer = input("Please enter your name: ")

# match Answer to that person's data in the data file (their row) and use their values to continue the program.
matches = [i for i, Person in enumerate(labels[0:,0]) if Person == Answer]

while not matches:
    print("Sorry, your name is not in the data. Please try again.")
    Answer = input("Please enter your name: ")
    matches = [i for i, Person in enumerate(labels[0:,0]) if Person == Answer]

if matches:
    print("Let's choose your drink,", Answer)
    row = matches[0]
    SleepinessLevel = data[row, 0]
    CaffeineLimit = data[row, 1]
    FavDrink = labels[row, 1]
    DrinksHad = data[row, 2]

if DrinksHad == 0: #First drink should always be water
    selectedDrink = "Water"
    print("To start your day right, you should drink", selectedDrink)
    DrinksHad = DrinksHad + 1
    savePersonData("PythonAssignmentIVD-Data.txt", row, SleepinessLevel, CaffeineLimit, DrinksHad)
    sys.exit()

if DrinksHad == 8: #Average drink consumption is 8 drinks per day.
    print("You have probably had enough to drink today. Please come back tomorrow!")
    sys.exit()
    
elif SleepinessLevel > 0 and CaffeineLimit > 0:
    selectedDrink = FavDrink # Favourite drinks are always prioritised if sleepiness and caffeine levels allow it.
    print("You should drink", selectedDrink)
    if FavDrink in CaffeinatedDrinksList:
        SleepinessLevel = SleepinessLevel - 1
        CaffeineLimit = CaffeineLimit - 1
        DrinksHad = DrinksHad + 1
        savePersonData("PythonAssignmentIVD-Data.txt", row, SleepinessLevel, CaffeineLimit, DrinksHad)
        sys.exit()
    if FavDrink in DecafDrinksList:
        selectedDrink = FavDrink
        print("You should drink", selectedDrink)
        DrinksHad = DrinksHad + 1
        savePersonData("PythonAssignmentIVD-Data.txt", row, SleepinessLevel, CaffeineLimit, DrinksHad)
        sys.exit()

elif SleepinessLevel == 0 or CaffeineLimit == 0 and FavDrink in CaffeinatedDrinksList:
    selectedDrink = random.choice(DecafDrinksList)
    print("You should drink " + selectedDrink + ". You have had enough caffeine for today.")
    DrinksHad = DrinksHad + 1
    savePersonData("PythonAssignmentIVD-Data.txt", row, SleepinessLevel, CaffeineLimit, DrinksHad)
