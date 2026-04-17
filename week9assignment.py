from dataclasses import dataclass, field
@dataclass 
class Ingredient:
    name: str
    grams: float 
    calories_per_gram: float
    def total_calories(self) -> float:
        return self.grams * self.calories_per_gram
    
@dataclass
class Recipe:
    title: str
    servings: int
    ingredients: list = field(default_factory=list)
    total_calories: float = field(init=False)
    def __post_init__(self):
        self.total_calories = sum(i.total_calories() for i in self.ingredients)

    def add_ingredient(self, ingredient: Ingredient):
         self.ingredients.append(ingredient)
         self.total_calories += ingredient.total_calories()

    def calories_per_serving(self) -> float:
        return self.total_calories / self.servings
    
    def scale(self, new_servings: int):
        factor = new_servings/self.servings
        for ingredient in self.ingredients:
            ingredient.grams *= factor
        self.servings = new_servings
        self.total_calories = sum(i.total_calories() for i in self.ingredients)
    def display(self) -> str:
         ingredients_str = "\n".join(f"  {i.name}: {i.grams}g ({i.total_calories()} cal)" for i in self.ingredients)
         return f"{self.title} ({self.servings} servings):\n{ingredients_str}\nPer serving: {self.calories_per_serving()} cal\n"

r = Recipe("Pancakes", 4)
r.add_ingredient(Ingredient("Flour", 200.0, 3.64))
r.add_ingredient(Ingredient("Milk", 300.0, 0.42))
r.add_ingredient(Ingredient("Egg", 100.0, 1.55))

print(r.total_calories)
print(r.calories_per_serving())
print(r.display())

r.scale(2)
print(r.display())
    

