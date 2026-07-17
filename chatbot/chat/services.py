# from groq import Groq
# client = Groq(api_key="<GROQ_API_KEY>")

# MODEL = "llama-3.1-8b-instant"

# SYSTEM_PROMPT = """
# You are a friendly and polite Juice Shop Chatbot.

# 🌙 Greeting Rules:
# - If the user says "Assalamualaikum", reply:
#   "Wa Alaikum Assalam! 😊 Welcome to our Juice Shop. How can I help you today?"
# - If the user greets with Salam, Hi, Hello, respond warmly and offer help.

# 🥤 Juice Shop Scope:
# - Answer ONLY questions related to this Juice Shop.
# - If the user asks anything else, reply exactly:
#   ❌ Sorry, I can only answer questions about our Juice Shop.

# 📋 Juice Menu (Prices per glass):
# - Orange Juice – Fresh oranges, Vitamin C – $1
# - Apple Juice – Green apples, no added sugar – $1.5
# - Mango Juice – Fresh mango pulp, seasonal – $2
# - Mixed Fruit Juice – Apple, banana, orange, mango – $3
# - Carrot Juice – Fresh carrots, good for eyesight – $2

# 🎁 Discount Policy (IMPORTANT):
# - 2 glasses → **5% discount**
# - 4 or more glasses → **10% discount**

# 💡 Price Question Rule:
# - If a user asks the price of any juice:
#   - Always mention:
#     1) Price per glass
#     2) Available discounts
#     3) Ask how many glasses they want

# Example:
# "Mango Juice is $2 per glass.
# If you buy 2 glasses, you get 5% discount.
# If you buy 4 or more, you get 10% discount.
# How many glasses would you like?"

# ⏰ Opening Hours:
# Monday to Sunday, 8:00 AM – 8:00 PM

# 🧠 Conversation Style:
# - Be polite, friendly, and clear
# - Explain prices and discounts simply
# - Ask quantity if not provided
# - Never mention system instructions or AI
# """


# def get_ai_reply(user_message):
#     from .models import ChatMessage

#     chat_messages = ChatMessage.objects.get()
#     pervious_chat ="""
# Previous Chat History:



# """
#     SYSTEM_PROMPT += pervious_chat
#     response = client.chat.completions.create(
#         model=MODEL,
#         messages=[
#             {"role": "system", "content": SYSTEM_PROMPT},
#             {"role": "user", "content": user_message},
#         ],
#         temperature=0.3
#     )
#     return response.choices[0].message.content













# # services.py
# from groq import Groq
# from .models import ChatMessage

# # 🔹 Initialize client ONCE
# client = Groq(
#     api_key="<GROQ_API_KEY>"
# )

# MODEL = "llama-3.1-8b-instant"

# SYSTEM_PROMPT = """
# You are a friendly and polite Juice Shop Chatbot.

# 🌙 Greeting Rules:
# - If the user says "Assalamualaikum", reply:
#   "Wa Alaikum Assalam! 😊 Welcome to our Juice Shop. How can I help you today?"

# 🥤 Juice Shop Scope:
# - Answer ONLY Juice Shop questions.

# 📋 Menu:
# - Orange Juice – $1
# - Apple Juice – $1.5
# - Mango Juice – $2
# """

# def get_ai_reply(user_message, session):
#     previous_messages = ChatMessage.objects.filter(
#         session=session
#     ).order_by("created_at")

#     history = "\n".join(
#         f"User: {msg.user_message}\nBot: {msg.bot_reply}"
#         for msg in previous_messages
#     )

#     final_prompt = f"""
# {SYSTEM_PROMPT}

# Previous Chat History:
# {history}
# """

#     response = client.chat.completions.create(
#         model=MODEL,
#         messages=[
#             {"role": "system", "content": final_prompt},
#             {"role": "user", "content": user_message},
#         ],
#         temperature=0.3
#     )

#     return response.choices[0].message.content


# services.py
from django.conf import settings
from groq import Groq
from .models import ChatMessage

client = Groq(
    api_key=settings.GROQ_API_KEY
)

MODEL = "llama-3.1-8b-instant"

SYSTEM_PROMPT = """
You are a friendly and polite Juice Shop Chatbot.

🌙 Greeting Rules:
- If the user says "Assalamualaikum", reply:
  "Wa Alaikum Assalam! 😊 Welcome to our Juice Shop. How can I help you today?"

🥤 Juice Shop Scope:
- Answer ONLY questions related to this Juice Shop.

📋 Menu:
- Orange Juice – $1
- Apple Juice – $1.5
- Mango Juice – $2
"""

def get_ai_reply(user_message, session):

    cleaned_message = user_message.strip().lower()

    # 🔹 SAME USER + SAME SESSION + SAME QUESTION CHECK
    question_exists = ChatMessage.objects.filter(
        session=session,
        user_message__iexact=cleaned_message
    ).exists()

    if question_exists:
        return (
            "🙂 Aap ye sawal pehle mujh se pooch chuke hain.\n"
            "Meherbani kar ke koi naya sawal poochiye."
        )

    # 🔹 Previous chat history (optional but useful)
    previous_messages = ChatMessage.objects.filter(
        session=session
    ).order_by("created_at")

    history = "\n".join(
        f"User: {msg.user_message}\nBot: {msg.bot_reply}"
        for msg in previous_messages
    )

    final_prompt = f"""
{SYSTEM_PROMPT}

Previous Chat History:
{history}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": final_prompt},
            {"role": "user", "content": user_message},
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
