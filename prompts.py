import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAi Api Key Not Found in env File")

def get_response(system_prompt, user_prompt):
      client = OpenAI(api_key=api_key)
      messages = [{"role": "system", "content": system_prompt},
      		  {"role": "user", "content": user_prompt}]  
      response = client.chat.completions.create(
      model="gpt-4o-mini", messages= messages, temperature=0
      )
      return response.choices[0].message.content

# Try the function with a system and user prompts of your choice 
response = get_response("You are an expert data scientist that explains complex concepts in understandable terms", "Define AI")
print(response)