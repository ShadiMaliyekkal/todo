from django.shortcuts import render,redirect
from .models import TodoItem
# Create your views here.
def index(request):
    todo_items = TodoItem.objects.filter(completed=False)  # Filter for incomplete todos
    complete_todo = TodoItem.objects.filter(completed=True)
    return render(request, 'index.html',{"todos": todo_items , 'complete_todo': complete_todo, })

def complete_todo(request, todo_id):
    todo_item = TodoItem.objects.get(id=todo_id)
    todo_item.completed = not todo_item.completed  # Toggle the completed status
    todo_item.save()
    return redirect('index')
def delete_todo(request, todo_id):
    todo_item = TodoItem.objects.get(id=todo_id)
    todo_item.delete()
    return redirect('index')


def add_todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        TodoItem.objects.create(title=title, description=description)
        return redirect('index')
    return render(request, 'add_todo.html')

from rest_framework import viewsets
from .models import TodoItem
from .serializers import TodoItemSerializer

class TodoItemViewSet(viewsets.ModelViewSet):
    queryset = TodoItem.objects.all().order_by('-created_at')
    serializer_class = TodoItemSerializer
