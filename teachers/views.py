from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import redirect, render

from .forms import TeacherForm
from .models import Teacher


@login_required
@permission_required("teachers.view_teacher", raise_exception=True)
def teacher_list(request):
    context = {"teachers": Teacher.objects.all()}
    return render(request, "teachers/teacher_list.html", context)


@login_required
@permission_required("teachers.add_teacher", raise_exception=True)
def teacher_create(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f"{teacher} a été ajouté(e).")
            return redirect("teachers:list")
    else:
        form = TeacherForm()
    context = {"form": form, "title": "Ajouter un enseignant"}
    return render(request, "teachers/teacher_form.html", context)
