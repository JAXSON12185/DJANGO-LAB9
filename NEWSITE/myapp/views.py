from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'index.html')  

def about(request):
    return render(request, 'about.html')  

def projects(request, project_id):
    return HttpResponse(f"<h1>Жоба №{project_id}</h1>") 

def info(request):
    ip = request.META.get('REMOTE_ADDR')
    browser = request.META.get('HTTP_USER_AGENT')
    return HttpResponse(f"IP: {ip} <br> Browser: {browser}")