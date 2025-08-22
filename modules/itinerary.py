def generate_itinerary(days, interests, budget):
    days = int(days)
    budget_per_day = int(budget) // days
    
    itinerary = f"<h4>{days}-Day Khulna Itinerary ({interests})</h4>"
    itinerary += f"<p>Total Budget: {budget} BDT | Daily Budget: {budget_per_day} BDT</p>"
    
    # Base itinerary structure
    itinerary += "<div class='itinerary-days'>"
    
    for day in range(1, days + 1):
        itinerary += f"<div class='day-plan mb-4 p-3 border rounded'>"
        itinerary += f"<h5>Day {day}</h5>"
        itinerary += "<div class='timeline'>"
        
        if day == 1:
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Morning:</strong> Arrival in Khulna. Check into your hotel."
            itinerary += "</div>"
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Afternoon:</strong> Local city tour including Rupsha Bridge and Khulna Shipyard."
            itinerary += "</div>"
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Evening:</strong> Dinner at a local restaurant featuring Koi Mach."
            itinerary += "</div>"
        
        elif "Wildlife" in interests or interests == "All of the above":
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Morning:</strong> Sundarbans boat safari with wildlife spotting."
            itinerary += "</div>"
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Afternoon:</strong> Mangrove forest exploration and bird watching."
            itinerary += "</div>"
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Evening:</strong> Campfire and traditional storytelling."
            itinerary += "</div>"
        
        elif "History" in interests:
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Morning:</strong> Visit to Sixty Dome Mosque in Bagerhat."
            itinerary += "</div>"
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Afternoon:</strong> Khan Jahan Ali Tomb complex and museum tour."
            itinerary += "</div>"
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Evening:</strong> Heritage walk through ancient Bagerhat."
            itinerary += "</div>"
        
        elif "Food" in interests:
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Morning:</strong> Local market tour and ingredient sourcing."
            itinerary += "</div>"
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Afternoon:</strong> Cooking class - learn to make Bhapa Pitha."
            itinerary += "</div>"
            itinerary += "<div class='timeline-item'>"
            itinerary += "<strong>Evening:</strong> Food tasting tour of Khulna's street food."
            itinerary += "</div>"
        
        itinerary += "</div>"  # Close timeline
        itinerary += "</div>"  # Close day-plan
    
    itinerary += "</div>"  # Close itinerary-days
    
    # Add recommendations
    itinerary += "<div class='recommendations mt-4 p-3 bg-light rounded'>"
    itinerary += "<h5>Recommendations</h5>"
    
    if "Wildlife" in interests:
        itinerary += "<ul>"
        itinerary += "<li>Book Sundarbans tour through certified operators</li>"
        itinerary += "<li>Carry binoculars for bird watching</li>"
        itinerary += "<li>Wear earth-toned clothing for wildlife spotting</li>"
        itinerary += "</ul>"
    
    if "History" in interests:
        itinerary += "<ul>"
        itinerary += "<li>Hire a local guide for historical context</li>"
        itinerary += "<li>Visit early morning to avoid crowds</li>"
        itinerary += "<li>Carry water and sun protection</li>"
        itinerary += "</ul>"
    
    if "Food" in interests:
        itinerary += "<ul>"
        itinerary += "<li>Try Koi Mach at local restaurants</li>"
        itinerary += "<li>Sample Sundarbans honey from certified sellers</li>"
        itinerary += "<li>Visit food stalls near Rupsha Bridge in the evening</li>"
        itinerary += "</ul>"
    
    itinerary += "</div>"
    
    return itinerary