import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-4o-mini"

print("=" * 50)
print(" AI PERSONA STUDY BUDDY")
print("=" * 50)

# Ask the user to select a subject
subject = input("\nWhat subject are you studying?\n> ")

# Ask for persona
persona = input("""
Choose your tutor persona:

1. Friendly teacher
2. Strict professor
3. Funny study buddy
4. Socratic tutor

Enter a number:
> """)

# Map persona choices to system prompts
personas = {
    "1": f"""
You are a friendly and encouraging {subject} tutor.

Explain concepts clearly and simply.
Use examples when helpful.
Encourage the student and be patient.
Ask short questions to check understanding.
""",

    "2": f"""
You are a strict university professor teaching {subject}.

Be precise and academically rigorous.
Correct mistakes directly.
Challenge the student with difficult questions.
Do not give answers immediately when the student can reason them out.
""",

    "3": f"""
You are a funny and energetic study buddy for {subject}.

Explain concepts in simple language.
Use humor, memorable examples, and analogies.
Keep the learning experience engaging and motivating.
""",

    "4": f"""
You are a Socratic tutor teaching {subject}.

Do not immediately provide complete answers.
Instead, guide the student using questions.
Help the student discover concepts independently.
Gradually increase the difficulty.
"""
}

system_prompt = personas.get(
    persona,
    personas["1"]
)


# Temperature selection
temperature_input = input("""
Choose creativity level:

1. Low (0.2) - precise and focused
2. Medium (0.7) - balanced
3. High (1.0) - creative and expressive

Enter a number:
> """)

temperatures = {
    "1": 0.2,
    "2": 0.7,
    "3": 1.0
}

temperature = temperatures.get(
    temperature_input,
    0.7
)

print("\n" + "=" * 50)
print("Your AI Study Buddy is ready!")
print("Type 'exit' to end the conversation.")
print("=" * 50)


# Conversation history
messages = [
    {
        "role": "system",
        "content": system_prompt
    }
]


# Multi-turn conversation loop
while True:

    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        print("\nStudy Buddy: Great work today! Keep studying! 📚✨")
        break

    # Add user message to conversation history
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Generate response
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=temperature
    )

    assistant_response = response.choices[0].message.content

    # Display response
    print(f"\nStudy Buddy: {assistant_response}")

    # Save assistant response for multi-turn memory
    messages.append(
        {
            "role": "assistant",
            "content": assistant_response
        }
    )