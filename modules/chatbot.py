import re

# Knowledge base for the chatbot
KNOWLEDGE_BASE = {
    r".*hello.*|.*hi.*|.*hey.*": "Hello! How can I help you with your Khulna travel plans?",
    r".*weather.*": "Khulna has a tropical climate. The best time to visit is from November to February when the weather is cool and dry.",
    r".*best time.*visit.*": "The ideal time to visit Khulna is during the winter months (November to February) when temperatures are pleasant.",
    r".*how to.*sundarbans.*": "You can visit Sundarbans by taking a boat from Mongla or Khulna. It's recommended to book a guided tour through certified operators.",
    r".*where to stay.*": "In Khulna city, you can find hotels ranging from budget to luxury. In Sundarbans, you can stay in forest rest houses or on a boat.",
    r".*local food.*": "Must-try foods in Khulna include Koi Machher Jhal (spicy climbing perch fish), Bhapa Pitha (steamed rice cakes), and fresh Sundarbans honey.",
    r".*emergency.*": "In case of emergency, call: Police - 999, Tourist Police - +880 41 761 777, Sundarbans Rescue - 01755 555 555",
    r".*transportation.*": "In Khulna, you can get around by CNG auto rickshaw (40-100 BDT/km), bicycle (200 BDT/day), or boat for Sundarbans tours (3000-8000 BDT/day).",
    r".*tour.*guide.*": "Licensed tour guides are available at the Khulna Tourist Information Center. You can also book guides through your hotel or tour operator.",
    r".*safety.*": "Always follow your guide's instructions, especially in Sundarbans. Avoid bright clothing, maintain safe distances from wildlife, and carry necessary medications."
}

DEFAULT_RESPONSE = "I'm sorry, I don't have information about that. Please contact the Khulna Tourist Information Center for assistance."

def get_chatbot_response(question):
    question = question.lower().strip()
    for pattern, response in KNOWLEDGE_BASE.items():
        if re.match(pattern, question):
            return response
    return DEFAULT_RESPONSE