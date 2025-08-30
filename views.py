from django.shortcuts import render
from .models import Form
from .forms import LoginForm




  #way1  
# username = request.Post.get('username')
# password = request.Post.get('password')
# data = login(username=username,password=password)
# data.save()


#way2
# name= request.Post.get('name')
# password= request.Post.get('password')
# data = LoginForm(name=name,password=password)
# data.save()

#way3

def home(request):
    return render(request, 'pages/home.html')

def form(request):
 LoginForm(request.Post).save()
 return render(request, 'pages/form.html',{'lf' : LoginForm()})

# Create your views here.from django.shortcuts import render

