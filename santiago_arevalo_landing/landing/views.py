from django.shortcuts import render

def inicio(request):
    return render(request, 'landing/inicio.html')

def lugares(request):
    return render(request, 'landing/lugares.html')

def servicios(request):
    return render(request, 'landing/servicios.html')

def contacto(request):
    return render(request, 'landing/contacto.html')
