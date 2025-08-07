import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("NVIDIA_API_KEY")

def jarvis_reply(message, lang='en'):
      try:
                response = openai.ChatCompletion.create(
                              model="gpt-4",  # fallback if NVIDIA API is routed via OpenAI
                              messages=[{"role": "system", "content": "You are a helpful assistant."},
                                                              {"role": "user", "content": message}]
                )
                return response.choices[0].message.content
except Exception as e:
        return f"Error:\n{e}\n"
