from google import genai
from dotenv import load_dotenv
#just a test to see if the gemini api key is working
load_dotenv()
client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Explain how a pencil works in a few words",
)

print(interaction.output_text)