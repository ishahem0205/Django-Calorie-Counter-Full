from django.urls import path
from .views import *
urlpatterns = [
    path('Dashboard/', DashboardPage, name="dashboard"),
    path('', loginPage, name="login"),
    path('signupPagge/', signupPagge, name="signup"),
    path('logoutPage/', logoutPage, name="logout"),


    path('profilePage/', profilePage, name="profilePage"),
    path('UpdateProfile/', UpdateProfile, name="UpdateProfile"),

    path('caloriePage/', caloriePage, name="caloriePage"),
    path('addcaloriePage/', addcaloriePage, name="addcaloriePage"),
    path('editcaloriePage/<int:id>/', editcaloriePage, name="editcalorie"),
    path('deleteCaloriePage/<int:id>/', deleteCaloriePage, name="deleteCalorie"),


]
