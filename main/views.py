from django.shortcuts import render, redirect
from .forms import DonationForm, ContactForm

def home(request):
    return render(request, 'main/home.html')

def about(request):
    return render(request, 'main/about.html')

def projects(request):
    return render(request, 'main/projects.html')

def donate(request):
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'main/donate_success.html')
    else:
        form = DonationForm()
    
    return render(request, 'main/donate.html', {'form': form})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'main/contact_success.html')
    else:
        form = ContactForm()
    
    return render(request, 'main/contact.html', {'form': form})