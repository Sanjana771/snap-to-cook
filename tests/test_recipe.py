from src.recipe_generator import generate_recipe

def test_recipe_has_steps_and_ingredients():
    recipe = generate_recipe("Demo", ["rice", "tomato"])
    assert recipe["ingredients"] == ["rice", "tomato"]
    assert len(recipe["steps"]) >= 1
