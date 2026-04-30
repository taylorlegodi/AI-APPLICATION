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


def get_response(system_prompt, user_prompt):
    """
    Sends a prompt to the OpenAI chat API and returns the assistant's response.

    Args:
        system_prompt (str): Instructions that define the assistant's behaviour.
        user_prompt (str): The question or message from the user.

    Returns:
        str: The assistant's reply as a plain string.
    """
    # Initialise the OpenAI client with the API key
    client = OpenAI(api_key=api_key)

    # Build the message history with system instructions and the user query
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    # Send the request to the model
    # temperature=0 ensures consistent, deterministic responses
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0
    )

    # Extract and return the assistant's text response
    return response.choices[0].message.content


# ──────────────────────────────────────────────
# Exercise 1: Basic Learning Advisor Chatbot
# ──────────────────────────────────────────────

# Define the system prompt using a role-playing approach.
# The advisor recommends both beginner and advanced textbooks
# based on the user's background and learning goals.
system_prompt = (
    "Act as a learning advisor who interprets learner queries and provides "
    "relevant textbook recommendations. Recommend both beginner and advanced "
    "textbooks based on the user's background and goals."
)

# A sample user query describing their background and learning interests
user_prompt = (
    "Hello there! I'm a beginner with a marketing background, and I'm really "
    "interested in learning about Python, data analytics, and machine learning. "
    "Can you recommend some books?"
)

# Get and print the advisor's response
response = get_response(system_prompt, user_prompt)
print("Exercise 1 Response:")
print(response)


# ──────────────────────────────────────────────
# Exercise 2: Learning Advisor with Guidelines
# ──────────────────────────────────────────────

# Base prompt defining the advisor's core role
base_system_prompt = (
    "Act as a learning advisor who receives queries from users mentioning their "
    "background, experience, and goals, and accordingly provides a response that "
    "recommends a tailored learning path of textbooks, including both beginner-level "
    "and more advanced options. "
)

# Behaviour guideline: prompt the chatbot to ask for missing information
behavior_guidelines = (
    "Ask the user about their background, experience, and goals "
    "whenever any of these is not provided in the prompt. "
)

# Response guideline: limit the number of recommendations
response_guidelines = "Recommend no more than three textbooks."

# Combine all three parts into one complete system prompt
system_prompt = base_system_prompt + behavior_guidelines + response_guidelines

# A user query that is missing background and experience details —
# the chatbot should ask a follow-up question based on the behaviour guideline
user_prompt = "Hey, I'm looking for courses on Python and data visualization. What do you recommend?"

# Get and print the advisor's response
response = get_response(system_prompt, user_prompt)
print("\nExercise 2 Response:")
print(response)