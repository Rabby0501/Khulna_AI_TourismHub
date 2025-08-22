from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm
from modules import itinerary, wildlife, chatbot

#22/6/25
from .models import HistorySection, Personality, FutureDevelopment

def home(request):
    return render(request, 'home.html')

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('home')
    return render(request, 'dashboard.html')

def attractions(request):
    return render(request, 'attractions.html')

def history(request):
    #return render(request, 'history.html')
    #22/6/25
    sections = HistorySection.objects.all()
    return render(request, 'history.html', {'sections': sections})
    

def culture(request):
    return render(request, 'culture.html')

def economy(request):
    return render(request, 'economy.html')

def education(request):
    return render(request, 'education.html')

def transportation(request):
    return render(request, 'transportation.html')

def personalities(request):
    #return render(request, 'personalities.html')
    #22/6/25
    people = Personality.objects.all()
    return render(request, 'personalities.html', {'personalities': people})

def future(request):
    #return render(request, 'future.html')
    #22/6/25
    developments = FutureDevelopment.objects.all()
    return render(request, 'future.html', {'developments': developments})

def itinerary_planner(request):
    itinerary_html = None
    if request.method == 'POST':
        days = request.POST.get('days', 3)
        interests = request.POST.get('interests', 'All of the above')
        budget = request.POST.get('budget', 15000)
        itinerary_html = itinerary.generate_itinerary(days, interests, budget)
    return render(request, 'itinerary.html', {'itinerary': itinerary_html})

def wildlife_identifier(request):
    result = None
    if request.method == 'POST' and request.FILES.get('image'):
        image_file = request.FILES['image']
        result = wildlife.identify_wildlife(image_file)
    return render(request, 'wildlife.html', {'result': result})

def tourism_chatbot(request):
    return render(request, 'chatbot.html')

def tourism_chatbot(request):
    answer = None
    question = None
    if request.method == 'POST':
        question = request.POST.get('question')
        answer = chatbot.get_chatbot_response(question)
    return render(request, 'chatbot.html', {'answer': answer, 'question': question})

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})