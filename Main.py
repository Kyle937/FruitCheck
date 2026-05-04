import requests
import json
def getFruitInfo(fruit):
    # end point
    goal = f"https://www.fruityvice.com/api/fruit/{fruit}"
    # request & response
    response = requests.get(goal)
    data = response.json()

    # collect
    name = data["name"]
    family = data["family"]
    order = data["order"]
    genus = data["genus"]
    calories = data["nutritions"]["calories"]
    fat = data["nutritions"]["fat"]
    sugar = data["nutritions"]["sugar"]
    carbohydrates = data["nutritions"]["carbohydrates"]
    protein = data["nutritions"]["protein"]

    # print
    print(f"name: {name}")
    print(f"family: {family}")
    print(f"order: {order}")
    print(f"genus: {genus}")
    print(f"nutritions:")
    print(f"    calories: {calories}")
    print(f"    fat: {fat}")
    print(f"    sugar: {sugar}")
    print(f"    carbohydrates: {carbohydrates}")
    print(f"    protein: {protein}")
    # print(f"{json.dumps(data, indent = 2)}")

print("where to")
getFruitInfo(input())