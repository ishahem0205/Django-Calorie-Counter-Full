from django.shortcuts import render,redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from datetime import date
from django.db.models import Sum
from .models import *
from .forms import *

@login_required
def DashboardPage(request):
    current_user= request.user
    today= date.today()

    consume_kcal=CalorieConsumption.objects.filter(
        user=current_user,
        date=today
    ).aggregate(Total_kcal=Sum('calories'))['Total_kcal'] or 0

    profile=ProfileModel.objects.filter(user=current_user).first()
    if profile:
        req_kcal=profile.bmr
    else:
        req_kcal = 0

    remaining = req_kcal - consume_kcal

    if consume_kcal == req_kcal:
        status = "Normal E Ase"
    elif consume_kcal > req_kcal:
        status = "Tmi Mota Hoye geso"
    else:
        status = "Tumi chikon"
  
    return render(request, 'dashboard.html', {
        'consume_kcal':consume_kcal,
        'req_kcal':req_kcal,
        'remaining':remaining,
        'status':status,
    })


def signupPagge(request):
    form_data=SignupForm()
    if request.method == "POST":
        form_data=SignupForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('login')
    return render(request, 'auth/signup.html', {'form_data':form_data})


def loginPage(request):
    form_data=LoginForm()
    if request.method == "POST":
        form_data=LoginForm(request,request.POST)
        if form_data.is_valid():
            user=form_data.get_user()
            login(request, user)
            return redirect('dashboard')
    return render(request, 'auth/login.html', {'form_data':form_data})


def logoutPage(request):
    logout(request)
    return redirect('login')

@login_required
def profilePage(request):
    data=ProfileModel.objects.filter(user=request.user).first()
    return render(request, 'profile.html', {'data':data})

@login_required
def UpdateProfile(request):
    current_user=request.user
    profile_data=ProfileModel.objects.filter(user=current_user).first()
    form_data=ProfileForm(instance=profile_data)
    if request.method=="POST":
        form_data=ProfileForm(request.POST, instance=profile_data)
        if form_data.is_valid():
            form_data=form_data.save(commit=False)
            if form_data.gender == "Male":
                bmr_data= 66.47+(13.75*form_data.weight) + (5.003*form_data.height) - (6.755*form_data.age)
            else:
                bmr_data=655.1+(9.563*form_data.weight)+(1.850*form_data.height) - (4.676*form_data.age)
            form_data.user = current_user
            form_data.bmr = bmr_data
            form_data.save()
            return redirect('profilePage')
    return render(request, 'master/form.html',{
        'form_data':form_data,
        'title':'Update Your Profile',
        'btn':'Update'
    })


@login_required
def caloriePage(request):
    data=CalorieConsumption.objects.filter(user=request.user)
    return render (request, 'calorie.html', {'data':data})


@login_required
def addcaloriePage(request):
    form_data=CalorieForm()
    if request.method=="POST":
        form_data=CalorieForm(request.POST)
        if form_data.is_valid():
            form_data=form_data.save(commit=False)
            form_data.user = request.user
            form_data.save()
            return redirect('caloriePage')
    return render(request, 'master/form.html', {
        'form_data':form_data,
        'title':"Add Your Consumption",
        'btn':"Add"
    })

@login_required
def editcaloriePage(request, id):
    data=CalorieConsumption.objects.get(id=id)
    form_data=CalorieForm(instance=data)
    if request.method=="POST":
        form_data=CalorieForm(request.POST, instance=data)
        if form_data.is_valid():
            form_data.save()
            return redirect('caloriePage')
    return render(request, 'master/form.html', {
        'form_data':form_data,
        'title':"Update Your Consumption",
        'btn':"Update"
    })

@login_required
def deleteCaloriePage(request, id):
    CalorieConsumption.objects.get(id=id).delete()
    return redirect('caloriePage')