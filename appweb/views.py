
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='/admin/login/') # Si no están logueados, los manda al login
def inicio(request):
    return render(request, 'inicio.html')
