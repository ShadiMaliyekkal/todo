from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter
from .views import TodoItemViewSet

router = DefaultRouter()
router.register(r'todos', TodoItemViewSet)

urlpatterns = [
    path('', views.index, name='index'),  
    path('complete/<int:todo_id>/', views.complete_todo, name='complete_todo'),
    path('delete/<int:todo_id>/', views.delete_todo, name='delete_todo'),
    path('add/', views.add_todo, name='add_todo'),
    path('api/', include(router.urls)),  # Changed from '' to 'api/'
]



