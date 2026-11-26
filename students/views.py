from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
 
def home(request):
    html = """
    <h1>Bienvenue dans School Manager</h1>
    <ul>
        <li><a href="/students/">Liste des étudiants</a></li>
        <li><a href="/students/1/">Détail de l'étudiant 1</a></li>
        <li><a href="/teachers/">Liste des enseignants</a></li>
        <li><a href="/courses/">Liste des cours</a></li>
        <li><a href="/about/">À propos de l'école</a></li>
    </ul>
    """
    return HttpResponse(html)

def student_list(request):
    return HttpResponse("Liste des étudiants")

def student_detail(request, id):
    return HttpResponse(f"Détail de l'étudiant {id}")

def teacher_list(request):
    return HttpResponse("Liste des enseignants")

def course_list(request):
    return HttpResponse("Liste des cours")


def about(request):
    return HttpResponse("School Manager : application de gestion de notre école.")