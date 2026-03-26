from django.shortcuts import render

# Create your views here.

def sum(request,num1,num2):
    return render(request,'num.html',context={'san':num1,'sanlar':num2})
