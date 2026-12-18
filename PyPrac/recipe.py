from dotenv import load_dotenv
from google import genai

load_dotenv(dotenv_path=".env")
client = genai.Client()

def generate_recipe(ingredients,cuisine,diet):
    """
    Generate a recipe using ingridents provided
    cuisine can be any type of cuisine like Italian, Mexican, etc.
    diet can be any type of diet like vegan, keto, etc.
    """
    prompt = f"""
    generate a food recipe using the following ingredients: {','.join(ingredients)}
    recipe should be of {cuisine} cuisine and should be suitable for a {diet} diet.
    """

    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
        timeout=30,
    )

    return response.output_text
    


recipe = generate_recipe(["chicken", "rice", "broccoli"], "Chinese", "keto")

print(recipe)