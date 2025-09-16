import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY=os.environ.get("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)

models = client.models.list()
for m in models.data:
    print(m.id)
