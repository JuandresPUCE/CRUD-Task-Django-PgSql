from django.shortcuts import render, redirect   
from .models import Task


# Create your views here.
def list_tasks(request):
    tasks = Task.objects.all()
    return render(request, template_name='list_task.html', context={'tasks': tasks})

# insertar datos en la base de datos SQL: insert into taskCRUD_task (title, description) values ('tarea 1', 'descripcion de la tarea 1');
def create_task(request):
    if request.method == "POST":
        Task.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description')
        )
        return redirect('/tasks/')

    return redirect('/tasks/')

# eliminar datos de la base de datos SQL: delete from taskCRUD_task where id = 1;
def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return redirect('/tasks/')