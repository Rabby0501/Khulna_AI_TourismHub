import random

import re

# Mock wildlife database
WILDLIFE_DB = {
    "tiger": {
        "name": "Royal Bengal Tiger",
        "scientific_name": "Panthera tigris tigris",
        "conservation_status": "Endangered",
        "habitat": "Mangrove forests of Sundarbans",
        "description": "The Royal Bengal Tiger is the national animal of Bangladesh. It is known for its power and strength.",
        "safety": "Extremely dangerous. Maintain at least 300m distance. Never travel without a forest guide."
    },
    "deer": {
        "name": "Spotted Deer",
        "scientific_name": "Axis axis",
        "conservation_status": "Least Concern",
        "habitat": "Grasslands and forest edges",
        "description": "Also known as chital, these deer are common in Sundarbans and are a primary prey of tigers.",
        "safety": "Generally harmless but can be skittish. Do not approach or feed."
    },
    "crocodile": {
        "name": "Saltwater Crocodile",
        "scientific_name": "Crocodylus porosus",
        "conservation_status": "Least Concern",
        "habitat": "Mangrove swamps and coastal areas",
        "description": "The largest living reptile, capable of growing over 6 meters in length.",
        "safety": "Highly dangerous. Stay away from water edges. Do not lean over boat sides."
    },
    "dolphin": {
        "name": "Irrawaddy Dolphin",
        "scientific_name": "Orcaella brevirostris",
        "conservation_status": "Endangered",
        "habitat": "Rivers and coastal waters",
        "description": "Known for their rounded forehead and short beak. They often swim in small groups.",
        "safety": "Do not disturb. Maintain a respectful distance. Boat engines should be turned off when near."
    }
}

def identify_wildlife(image_file):
    filename = image_file.name.lower()
    
    # Match species based on filename keywords
    if 'tiger' in filename:
        return WILDLIFE_DB['tiger']
    elif 'deer' in filename:
        return WILDLIFE_DB['deer']
    elif 'croc' in filename:
        return WILDLIFE_DB['crocodile']
    elif 'dolphin' in filename:
        return WILDLIFE_DB['dolphin']
    
    # Try to match based on common patterns
    if re.search(r'royal|bengal|tiger', filename):
        return WILDLIFE_DB['tiger']
    elif re.search(r'spotted|deer|chital', filename):
        return WILDLIFE_DB['deer']
    elif re.search(r'croc|gharial|reptile', filename):
        return WILDLIFE_DB['crocodile']
    elif re.search(r'dolphin|irrawaddy|whale', filename):
        return WILDLIFE_DB['dolphin']
    
    # Fallback to random if no match
    species = list(WILDLIFE_DB.keys())
    return WILDLIFE_DB[random.choice(species)]