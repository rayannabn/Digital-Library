
from django.shortcuts import render

# Create your views here.

def login(request): 
    print("working")
    if request.method =='POST':
        print(f'username :{request.POST.get("username")}')
        print(f'password: {request.POST.get("password")}')

    return render(request, 'authentication/login.html') 

def register(request):
    return render(request, "authentication/register.html")

def logut(request):
    return render(request, "authentication/login.html")

