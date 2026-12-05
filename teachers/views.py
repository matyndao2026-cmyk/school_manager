from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required

from .models import Teacher
from .forms import TeacherForm


# LISTE DES ENSEIGNANTS
@login_required
@permission_required("teachers.view_teacher", raise_exception=True)
def teacher_list(request):
    teachers = Teacher.objects.all()

    context = {
        "teachers": teachers,
    }

    return render(request, "teachers/teacher_list.html", context)


# LISTE DES COURS
@login_required
@permission_required("teachers.view_teacher", raise_exception=True)
def course_list(request):
    courses = [
        {"nom": "Mathématiques", "classe": "L1"},
        {"nom": "Informatique", "classe": "L2"},
        {"nom": "Français", "classe": "L1"},
    ]

    context = {
        "courses": courses,
    }

    return render(request, "teachers/course_list.html", context)


# AJOUTER UN ENSEIGNANT
@login_required
@permission_required("teachers.add_teacher", raise_exception=True)
def teacher_create(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)

        if form.is_valid():
            teacher = form.save()
            messages.success(
                request,
                f"L'enseignant {teacher} a été ajouté avec succès."
            )
            return redirect("teachers:teacher_list")
    else:
        form = TeacherForm()

    context = {
        "form": form,
        "title": "Ajouter un enseignant",
    }

    return render(request, "teachers/teacher_form.html", context)


# MODIFIER UN ENSEIGNANT
@login_required
@permission_required("teachers.change_teacher", raise_exception=True)
def teacher_update(request, id):
    teacher = get_object_or_404(Teacher, id=id)

    if request.method == "POST":
        form = TeacherForm(request.POST, instance=teacher)

        if form.is_valid():
            form.save()
            messages.success(request, "Enseignant modifié avec succès.")
            return redirect("teachers:teacher_list")
    else:
        form = TeacherForm(instance=teacher)

    context = {
        "form": form,
        "title": "Modifier un enseignant",
    }

    return render(request, "teachers/teacher_form.html", context)


# SUPPRIMER UN ENSEIGNANT
@login_required
@permission_required("teachers.delete_teacher", raise_exception=True)
def teacher_delete(request, id):
    teacher = get_object_or_404(Teacher, id=id)

    if request.method == "POST":
        teacher.delete()
        messages.success(request, "Enseignant supprimé avec succès.")
        return redirect("teachers:teacher_list")

    return render(
        request,
        "teachers/teacher_confirm_delete.html",
        {"teacher": teacher}
    )