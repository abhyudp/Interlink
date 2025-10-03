import json
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .models import ContactForm, Project, ProjectForm
    



def create_project(request, username):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.user = request.user
            project.save()
            return redirect('main_page', username=username)

            
    else:
        form = ProjectForm()

    return render(request, 'Making project', {'form': form, 'username': username})

def main_page(request):
    projects = Project.objects.filter(user=request.user)
    username = request.user.username

    return render(request, 'main_page.html', {
        'name': username,
        'projects': projects,
        'is_valid': True,
    })

def contact_view(request, username):
    username = 'unknown'
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            request.session['username'] = username
    else:
        form = ContactForm()

    return render(request, 'login.html', {'form': form, 'username': username, 'is_valid': True, 'appear': True})
    return redirect('create_project', username=username)
    

def index(request):
    return render(request, 'homepage.html')

def your_projects(request):
    projects = Project.objects.filter(user=request.user)
    return render(request, 'main_page.html', {'projects': projects, 'amount': projects.exists()})

