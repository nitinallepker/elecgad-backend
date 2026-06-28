from ai import generate
from prompts import (
    brand_prompt,
    model_prompt,
    location_prompt,
    store_prompt,
    summary_prompt,
)

sessions = {}

YES_WORDS = [
    "yes",
    "y",
    "yeah",
    "yep",
    "sure",
    "ok",
    "okay",
    "continue",
    "proceed",
    "go ahead",
    "why not"
]

NO_WORDS = [
    "no",
    "n",
    "nope",
    "cancel",
    "stop",
    "not now"
]


def get_session(session_id):

    if session_id not in sessions:

        sessions[session_id] = {

            "step": "WAITING_FOR_GADGET",

            "user_request": "",

            "brands": "",

            "models": "",

            "location": ""

        }

    return sessions[session_id]


def electronics_question(user_input):

    prompt = f"""
You are an Electronics Purchase Assistant.

Determine whether the following user question is related to electronics, gadgets,
consumer appliances, specifications, buying decisions, technology products,
TVs, ACs, refrigerators, washing machines, smartphones, laptops, audio products,
home appliances, warranties, EMI, installation, power consumption,
or electronics purchasing.

Reply ONLY with:

YES

or

NO

User Question:
{user_input}
"""

    result = generate(prompt)

    return "YES" in result.upper()


def answer_electronics_question(user_input):

    prompt = f"""
You are an expert Electronics Purchase Assistant.

Answer the user's electronics-related question clearly and helpfully.

User Question:
{user_input}
"""

    return generate(prompt)


def process_message(session_id, message):

    session = get_session(session_id)

    step = session["step"]

    user_input = message.strip()

    user_lower = user_input.lower()

    # ---------------------------------------------------
    # STEP 1 : Gadget + Budget
    # ---------------------------------------------------

    if step == "WAITING_FOR_GADGET":

        session["user_request"] = user_input

        reply = generate(
            brand_prompt(user_input)
        )

        session["step"] = "WAITING_FOR_BRANDS"

        return reply

    # ---------------------------------------------------
    # STEP 2 : Brand Selection
    # ---------------------------------------------------

    elif step == "WAITING_FOR_BRANDS":

        if "?" in user_input:

            return (
                "Please choose one or more brands from the recommended list.\n\n"
                "Example:\n"
                "Samsung\n"
                "Sony\n"
                "LG\n"
                "Samsung, Sony"
            )

        session["brands"] = user_input

        reply = generate(
            model_prompt(
                session["user_request"],
                session["brands"]
            )
        )

        session["step"] = "WAITING_FOR_MODELS"

        return reply

    # ---------------------------------------------------
    # STEP 3 : Model Selection
    # ---------------------------------------------------

    elif step == "WAITING_FOR_MODELS":

        if "?" in user_input:

            return (
                "Please select one or more models from the models shown above.\n\n"
                "Example:\n"
                "Model 1\n"
                "Model 2"
            )

        session["models"] = user_input

        session["step"] = "WAITING_FOR_LOCATION"

        return location_prompt()

    # ---------------------------------------------------
    # STEP 4 : Location
    # ---------------------------------------------------

    elif step == "WAITING_FOR_LOCATION":

        session["location"] = user_input

        reply = generate(
            store_prompt(
                session["location"],
                session["models"]
            )
        )

        session["step"] = "WAITING_FOR_SUMMARY"

        return reply

    # ---------------------------------------------------
    # STEP 5 : Summary Decision
    # ---------------------------------------------------

    elif step == "WAITING_FOR_SUMMARY":

        if user_lower in YES_WORDS:

            summary = generate(
                summary_prompt(
                    session["models"],
                    session["location"]
                )
            )

            session["step"] = "HELP_MODE"

            return (
                summary
                + "\n\n---\n\n"
                + "If you have any questions about electronics, gadgets, specifications, features, warranties, installation, EMI options, power consumption, or buying decisions, feel free to ask. I will help clarify any doubts you may have."
            )

        elif user_lower in NO_WORDS:

            session["step"] = "HELP_MODE"

            return (
                "No problem.\n\n"
                "If you have any questions about electronics, gadgets, specifications, features, warranties, installation, EMI options, power consumption, or buying decisions, feel free to ask."
            )

        else:

            return (
                "Please reply with Yes or No.\n\n"
                "Examples:\n"
                "Yes\n"
                "Yeah\n"
                "Sure\n"
                "Okay\n"
                "No"
            )

    # ---------------------------------------------------
    # HELP MODE
    # ---------------------------------------------------

    elif step == "HELP_MODE":

        if electronics_question(user_input):

            return answer_electronics_question(user_input)

        return (
            "I am designed to assist with electronics purchases, gadgets, appliances, specifications, product comparisons, and related buying decisions.\n\n"
            "Please ask an electronics-related question."
        )