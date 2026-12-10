def generate_recipe(label, ingredients):
    """Simple local recipe template; replace with a trained NLP/Transformer model for research use."""
    title = f"Suggested {label.title()} Recipe"
    steps = [
        "Wash and prepare the ingredients. Chop vegetables into suitable pieces.",
        "Heat a little oil in a pan and add the aromatic ingredients and spices.",
        "Add the remaining ingredients and cook until they are tender and well combined.",
        "Taste and adjust seasoning. Add a little water if needed and simmer until ready.",
        "Serve warm. Check that all ingredients are fully cooked and suitable for your dietary needs."
    ]
    return {"title": title, "time": "25–35 minutes (estimate)", "ingredients": ingredients, "steps": steps}
