from django.shortcuts import render
from eventapp import views

def index(request):
    return render(request,'index.html')
   

# Create your views here.
