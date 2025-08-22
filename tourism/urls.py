from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('attractions/', views.attractions, name='attractions'),
    path('history/', views.history, name='history'),
    path('culture/', views.culture, name='culture'),
    path('itinerary/', views.itinerary_planner, name='itinerary'),
    path('wildlife/', views.wildlife_identifier, name='wildlife'),
    path('chatbot/', views.tourism_chatbot, name='chatbot'),
    
    # Authentication URLs
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', views.signup, name='signup'),
    
    # ... existing paths ...
    path('economy/', views.economy, name='economy'),
    path('education/', views.education, name='education'),
    path('transportation/', views.transportation, name='transportation'),
    path('personalities/', views.personalities, name='personalities'),
    path('future/', views.future, name='future'),
]