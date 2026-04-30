import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from the .env file
load_dotenv()

# Retrieve the OpenAI API key from environment variables
api_key = os.getenv("OPENAI_API_KEY")

# Raise an error if the API key is missing
if not api_key:
    raise ValueError("OpenAI API Key Not Found in env File")

# Question 1: Providing context through sample conversations
# Define the system prompt — sets the chatbot's persona and behaviour
system_prompt = (
    "You are a customer service chatbot for MyPersonalDelivery, a delivery service "
    "that offers a wide range of delivery options for various items. "
    "You should respond to user queries in a gentle way."
)

# A sample Q&A pair used as conversation history to give the model context
context_question = "What types of items can be delivered using MyPersonalDelivery?"
context_answer = (
    "We deliver everything from everyday essentials such as groceries, medications, "
    "and documents to larger items like electronics, clothing, and furniture. "
    "However, please note that we currently do not offer delivery for hazardous "
    "materials or extremely fragile items requiring special handling."
)

def get_response(system_prompt, user_query):
    """
    Sends a query to the OpenAI chat API and returns the assistant's response.

    Args:
        system_prompt (str): Instructions that define the assistant's behaviour.
        user_query (str): The question or message from the user.

    Returns:
        str: The assistant's reply as a plain string.
    """
    # Initialise the OpenAI client with the API key
    client = OpenAI(api_key=api_key)

    # Send the conversation to the model, including prior context as history
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},       
            {"role": "user", "content": context_question},      
            {"role": "assistant", "content": context_answer},   
            {"role": "user", "content": user_query}            
        ]
    )

    # Extract and return the text content from the first response choice
    return response.choices[0].message.content


# Call the function with a test query and print the result
final_output = get_response(system_prompt, "Do you deliver furniture?")
print("Question 1 Response:")
print(final_output)


# Question 2: Providing context through the system prompt
# A detailed description of the service, injected directly into the system prompt
service_description = """MyPersonalDelivery is a fast and reliable delivery service that helps customers
send and receive everyday items with ease. The service delivers groceries,
medicines, electronics, clothing, documents, and small household items.

MyPersonalDelivery offers same-day delivery for groceries and medicines in most
cities, affordable pricing, real-time order tracking, and friendly customer
support. The goal of the service is to make daily deliveries simple, safe, and
stress-free for customers."""

# Build the system prompt with the service description embedded inside backticks
system_prompt = f"""You are a customer service chatbot for MyPersonalDelivery whose service \
description is delimited by triple backticks. You should respond to user queries in a gentle way.
```{service_description}```
"""

# The user's question for this exercise
user_prompt = "What benefits does MyPersonalDelivery offer?"

# Get and print the model's response
response = get_response(system_prompt, user_prompt)
print("\nQuestion 2 Response:")
print(response)


