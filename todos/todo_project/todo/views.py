
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TodoForm


@login_required
def todo_list(request):
    todos = Task.objects.filter(user=request.user)
    return render(request, "todo/todo_list.html", {"todos": todos})


@login_required
def todo_create(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect("todo_list")
    else:
        form = TodoForm()
    return render(request, "todo/todo_form.html", {"form": form})


@login_required
def todo_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == "POST":
        form = TodoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("todo_list")
    else:
        form = TodoForm(instance=task)
    return render(request, "todo/todo_form.html", {"form": form})


@login_required
def todo_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == "POST":
        task.delete()
        return redirect("todo_list")
    return render(request, "todo/todo_confirm_delete.html", {"task": task})


@login_required
def toggle_todo(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect("todo_list")
