from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializers import TaskSerializer
from .scoring import calculate_priority_score  # FIXED IMPORT


# ----------------------------------------------
# CREATE + LIST TASKS
# ----------------------------------------------
@api_view(["GET", "POST"])
def task_list_create(request):
    if request.method == "GET":
        tasks = Task.objects.all().order_by("-created_at")
        return Response(TaskSerializer(tasks, many=True).data)

    if request.method == "POST":
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Task added successfully!", "task": serializer.data},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ----------------------------------------------
# DELETE TASK BY ID
# ----------------------------------------------
@api_view(["DELETE"])
def delete_task(request, pk):
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response({"error": "Task not found!"}, status=404)

    task.delete()
    return Response({"message": "Task deleted successfully!"})


# ----------------------------------------------
# ANALYZE TASKS (PDF RULE)
# ----------------------------------------------
@api_view(["POST"])
def analyze_tasks(request):
    tasks = request.data.get("tasks", [])

    if not tasks:
        return Response({"error": "No tasks provided"}, status=400)

    scored = [calculate_priority_score(t) for t in tasks]
    scored.sort(key=lambda x: x["score"], reverse=True)

    return Response({
        "tasks": scored,
        "top3": scored[:3]
    })


# ----------------------------------------------
# SUGGEST TOP 3 TASKS FROM DB
# ----------------------------------------------
@api_view(["GET"])
def suggest_tasks(request):
    tasks = Task.objects.all()

    if not tasks:
        return Response({"top3": []})

    scored = [
        calculate_priority_score(TaskSerializer(task).data)
        for task in tasks
    ]

    scored.sort(key=lambda x: x["score"], reverse=True)

    return Response({"top3": scored[:3]})
