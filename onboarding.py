import re

user_state = {
    "name": None,
    "email": None,
    "phone": None,
    "nudged": False
}

def is_valid_email(email: str) -> bool:
    return re.match(r"[^@]+@[^@]+\.[^@]+", email) is not None

def is_valid_phone(phone: str) -> bool:
    return phone.isdigit() and 10 <= len(phone) <= 13


def onboarding_complete():
    return all(user_state.values())


def handle_onboarding(message: str):
    msg = message.strip()

    if not user_state["name"]:
        user_state["name"] = msg
        return "Thanks! Could you share your email?"

    if not user_state["email"]:
        if not is_valid_email(msg):
            return "That email doesn’t look valid. Please try again."
        user_state["email"] = msg
        return "Great. Lastly, what’s your phone number?"

    if not user_state["phone"]:
        if not is_valid_phone(msg):
            return "That phone number doesn’t look valid. Please try again."
        user_state["phone"] = msg
        return "You’re all set 🎉 How can I help you now?"

    return None


def maybe_nudge():
    if not onboarding_complete() and not user_state["nudged"]:
        user_state["nudged"] = True
        return "I don’t have that information from Occams Advisory."
    
    return None


def looks_like_onboarding_input(message: str) -> bool:
    msg = message.strip()

    # email
    if "@" in msg and "." in msg:
        return True

    # phone
    if msg.isdigit() and 10 <= len(msg) <= 13:
        return True

    # name (single word, alphabet only)
    if msg.isalpha() and len(msg.split()) == 1:
        return True

    return False
