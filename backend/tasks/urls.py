from django.urls import path
from .views import (
    task_list_create,
    delete_task,
    analyze_tasks,
    suggest_tasks
)

urlpatterns = [
    path('', task_list_create),               # GET + POST /api/tasks/
    path('<int:pk>/', delete_task),           # DELETE /api/tasks/<id>/
    path('analyze/', analyze_tasks),          # POST /api/tasks/analyze/
    path('suggest/', suggest_tasks),          # GET /api/tasks/suggest/
]
