from django.shortcuts import render

# Create your views here.
def index(request):
    empleados = [
        {'nombre': 'Alice', 'materia': 'Ingles', 'salario': 60000},
        {'nombre': 'Bob', 'materia': 'Español', 'salario': 55000},
        {'nombre': 'Charlie', 'materia': 'Gerente de Proyecto', 'salario': 70000},
    ]
    return render(request, 'index.html', {'empleados': empleados})