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

# Initialise the OpenAI client with the API key
client = OpenAI(api_key=api_key)

# Question 1: Creating a dual-prompt get_response() function

def get_response(system_prompt, user_prompt):
    """
    Sends a system and user prompt to the OpenAI chat API and returns the response.

    Args:
        system_prompt (str): Instructions that define the assistant's behaviour.
        user_prompt (str): The question or message from the user.

    Returns:
        str: The assistant's reply as a plain string.
    """
    # Build the conversation messages with the system and user roles
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    # Send the messages to the model; temperature=0 ensures consistent responses
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0
    )

    # Extract and return the assistant's reply
    return response.choices[0].message.content


# Test the function with a data science system prompt and a simple user query
response = get_response(
    "You are an expert data scientist that explains complex concepts in understandable terms",
    "Define AI"
)
print("Question 1 Response:")
print(response)


# Question 2: Behavioral control of a customer chatbot
# Base persona for the customer service chatbot
base_system_prompt = (
    "You are a friendly and professional customer service chatbot for TechStore, "
    "an online electronics retailer. Always respond politely and helpfully."
)

# Condition: how the chatbot should handle order tracking requests
order_number_condition = (
    "If the user asks about an order, politely ask them to provide their order number "
    "so you can assist them further."
)

# Condition: how the chatbot should handle technical issue reports
technical_issue_condition = (
    "I'm sorry to hear about your issue with your device. "
    "If the user is reporting a technical issue, empathise with them and guide them "
    "through basic troubleshooting steps before escalating."
)

# Combine the base prompt and behavioural conditions into one refined system prompt
# Each condition is wrapped in triple backticks to clearly separate instructions
refined_system_prompt = f"""
{base_system_prompt}

Behavioural guidelines:
````{order_number_condition}```
```{technical_issue_condition}```
"""

# Test the chatbot with a technical issue query
response_1 = get_response(refined_system_prompt, "My laptop screen is flickering. What should I do?")

# Test the chatbot with an order tracking query
response_2 = get_response(refined_system_prompt, "Can you help me track my recent order?")

print("\nQuestion 2 Responses:")
print("Response 1:", response_1)
print("Response 2:", response_2)