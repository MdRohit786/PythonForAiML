from dotenv import load_dotenv
load_dotenv(dotenv_path=".env")
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="who is salman khan",
    timeout=30,
)

print(interaction.output_text)


# from dotenv import load_dotenv
# from google import genai
# import os

# # Load environment variables
# load_dotenv()

# # Create Gemini client
# client = genai.Client(
#     api_key=os.getenv("GOOGLE_API_KEY")
# )

# # Send prompt
# interaction = client.interactions.create(
#     model="gemini-4-carbon",
#     input="Explain how AI works in a few words",
#     store=False
# )

# # Print response
# print(interaction.output_text)
