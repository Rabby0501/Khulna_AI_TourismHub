khulna_terms = {
    # Attractions
    "Sundarbans": "সুন্দরবন",
    "Sixty Dome Mosque": "ষাট গম্বুজ মসজিদ",
    "Rupsha Bridge": "রূপসা ব্রিজ",
    "Bagerhat": "বাগেরহাট",
    "KU Botanical Garden": "খুলনা বিশ্ববিদ্যালয় বোটানিক্যাল গার্ডেন",
    "Khulna Shipyard": "খুলনা শিপইয়ার্ড",
    
    # Food
    "Bhapa Pitha": "ভাপা পিঠা",
    "Koi Mach": "কই মাছ",
    "Chui Jhal": "চুই ঝাল",
    "Sundarbans Honey": "সুন্দরবনের মধু",
    
    # Wildlife
    "Royal Bengal Tiger": "বাংলার বাঘ",
    "Spotted Deer": "চিত্রা হরিণ",
    "Saltwater Crocodile": "লোনা পানির কুমির",
    "Irrawaddy Dolphin": "শুশুক",
    
    # Cultural
    "Rush Mela": "রুশ মেলা",
    "Pohela Boishakh": "পহেলা বৈশাখ",
    "Nouka Baich": "নৌকা বাইচ",
    "Shital Pati": "শীতল পাটি",
    "Nakshi Kantha": "নকশি কাঁথা",
    
    # General Terms
    "Attractions": "দর্শনীয় স্থান",
    "Culture": "সংস্কৃতি",
    "Plan Trip": "ভ্রমণ পরিকল্পনা",
    "Wildlife ID": "বন্যপ্রাণী শনাক্তকরণ",
    "Your Personalized Itinerary": "আপনার ব্যক্তিগত ভ্রমণ পরিকল্পনা",
    "Best Viewing Season": "দেখার সেরা মৌসুম",
    "Conservation Status": "সংরক্ষণের অবস্থা",
    "Identified": "শনাক্তকৃত",
    "Emergency Contacts": "জরুরী যোগাযোগ",
    "Tourist Services": "পর্যটন সেবা",
    "Local Transportation": "স্থানীয় পরিবহন",
    "Chat with Guide": "গাইডের সাথে কথা বলুন",
    "Quick Information": "দ্রুত তথ্য",
    "Ask about Khulna...": "খুলনা সম্পর্কে জিজ্ঞাসা করুন...",
    "Ask": "জিজ্ঞাসা করুন",
    "Try asking": "জিজ্ঞাসা করার চেষ্টা করুন",
    "You": "আপনি",
    "Guide": "গাইড",
    "Sorry, I encountered an error": "দুঃখিত, আমি একটি ত্রুটির সম্মুখীন হয়েছি"
}

def translate(text, lang="en"):
    if lang == "bn":
        for eng, bn in khulna_terms.items():
            text = text.replace(eng, bn)
    return text