import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAi Api Key Not Found in env File")

def get_response(prompt):
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model ="gpt-4o-mini",
        max_completion_tokens= 400,
        messages= [{"role":"user", "content":prompt}]
    )
    return response.choices[0].message.content

prompt="""Replace car with plane and adjust phrase:
A car is a vehicle that is typically powered by an internal combustion engine or an electric motor. It has four wheels, and is designed to carry passengers and/or cargo on roads or highways. Cars have become a ubiquitous part of modern society, and are used for a wide variety of purposes, such as commuting, travel, and transportation of goods. Cars are often associated with freedom, independence, and mobility."""
        
response = get_response(prompt)
print(response)

chat = """
Customer: My internet is very slow.
Agent: I’m sorry to hear that. Have you tried restarting the router?
Customer: Yes, but it didn’t help.
Agent: I will escalate this issue to our technical team.
"""
prompt =f"Summarize the following customer support chat in 2 sentences:\n{chat}"

new_response=get_response(prompt)
print(new_response)