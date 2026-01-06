"""
Requirements:

Start with a list of 3 favorite foods.

Print all foods using a loop.

Ask user to add 2 more foods using input() and append().

Print the updated list.

Ask user for a food to remove. Remove it if it exists.

Print the final list and its length.

Bonus: Print foods longer than 5 letters.
"""

foods = ["Pasta","Noodles","Pizza"]
for food in foods:
    print(food)

for i in range(2):
    new_food = input("Enter a food more: ")
    print(new_food)
    foods.append(new_food)
    print()

print("updated list: ")
for food in foods:
    print(food)
print()
print("Length of food: ",len(foods))
print()

rfood = input("Enter food to remove: ") #rfood means remove food
if rfood in foods:
    foods.remove(rfood)
    print(f"{rfood} is removed successfully!")
else:
    print(f"{rfood} is not in the list.")

print()

print("Foods having length more than 5: ")
for food in foods:
    if len(food)>5:
      print(food)