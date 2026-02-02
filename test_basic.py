from onboarding import is_valid_email, is_valid_phone, handle_onboarding, onboarding_complete
from chat_logic import find_relevant_chunks

def test_valid_email():
    assert is_valid_email("test@example.com")
    assert not is_valid_email("bad-email")

def test_valid_phone():
    assert is_valid_phone("9876543210")
    assert not is_valid_phone("123")

def test_unknown_question_returns_empty():
    res = find_relevant_chunks("What is Occams Advisory stock price?")
    assert res == []

def test_onboarding_flow():
    # reset state implicitly by calling in order
    assert handle_onboarding("Adi") is not None
    assert handle_onboarding("adi@gmail.com") is not None
    assert handle_onboarding("9876543210") is not None
    assert onboarding_complete()
