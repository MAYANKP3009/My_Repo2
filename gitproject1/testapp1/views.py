

from django.shortcuts import render

# Create your views here.
def welcome_view(request):
    print('This is 2nd Updation of views')
    return render(request,'testapp1/home.html')