from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_http_methods, require_POST
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Task
from .forms import TaskForm
from functools import wraps

# CUSTOM PYTHON DECORATOR
# To protect API views so that only authenticated users can access them.
# view_func - Represents the view being decorated
def api_login_required(view_func):

    # Preserves metadata from the original function 
    # such as its name, documentation string, and annotations
    # By default, without @wraps, the function name is "wrapper"
    @wraps(view_func)

    # Executes this wrapper first before executing the original function
    # *args and **kwargs receives additional positional and keyword arguments.
    def wrapper(request, *args, **kwargs):

        # Return error JSON response if user is not logged in.
        if not request.user.is_authenticated:
            return JsonResponse(
                {"error": "Authentication required"},
                status=403
            )

        # Return the original view if user is logged-in.
        return view_func(request, *args, **kwargs)

    # Returns the function itself because Django needs to execute it later, 
    # whenever an HTTP request arrives.
    return wrapper 


def home(request):
    if request.user.is_authenticated:
        username = request.user.username
    else:
        username = "Guest"

    context = {
        "app_name": "TaskFlow",
        "username": username,
        "description": "Manage your daily tasks efficiently."        
    }

    # Django already knows to look for this file inside templates.
    return render(request, "tasks/home.html", context)


def register(request):
    # Check is visitor is an authenticated user.
    if request.user.is_authenticated:
        return redirect("tasks:dashboard")

    if request.method == "POST":
        # Bind submitted registration information to built-in user creation form.
        form = UserCreationForm(request.POST)

        # If form is valid, create the user account and store hashed password.
        if form.is_valid():
            form.save()

            # Redirect to login page after successful registration
            return redirect("tasks:login")
    else:
        form = UserCreationForm()

    context = {
        "form":form
    }

    return render(request, "tasks/register.html", context)


def about(request):
    return HttpResponse("Welcome to About")


# Reusable helper function (DRY principle)
# "user" receives the user whose statistics are needed
def get_task_statistics(user):
    # Retrieve tasks with the current user as the owner
    tasks = Task.objects.filter(owner=user)

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(completed=True).count()
    pending_tasks = total_tasks - completed_tasks

    completion_rate = (
        round(completed_tasks / total_tasks * 100, 2)
        if total_tasks > 0
        else 0
    )

    return {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "completion_rate": completion_rate
    }

@login_required
def dashboard(request):
    # Python ORM(Object-Relational Mapper)
    # A library to manipulated database records with Python

    # Retrieves the search paramater value
    search = request.GET.get("search", "").strip()

    # This now contains QuerySet containing Django model instances. 
    tasks = Task.objects.filter(
        owner=request.user # Current user
    ).order_by("id")

    if search:
        # Get tasks based on the search parameter
        tasks = tasks.filter(
            # Performs a case-insensitive substring lookup for title and description.
            # Uses Django Q objects to combine lookup conditions with a logical OR(|).
            Q(title__icontains=search) |
            Q(description__icontains=search)  
        )

    statistics = get_task_statistics(request.user)

    context = {
        "app_name": "TaskFlow",
        "username": request.user.username,
        "tasks": tasks,
        "search": search,
        **statistics # unpack key-value pairs
    }

    return render(request, "tasks/dashboard.html", context)


# TASK CREATE VIEW
@login_required
def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            # Creates a model instance WITHOUT immediately inserting it into the database.
            task = form.save(commit=False)

            # Modify the object's owner field
            task.owner = request.user

            # Finally persist
            task.save()

            messages.success(request, "Task created succesfully.")

            return redirect("tasks:dashboard")
    else:
        form = TaskForm()

    context = {
        "form": form,
        "page_title": "Create Task",
        "button_text": "Create Task"        
    }

    return render(
        request,
        "tasks/task_form.html",
        context
    )


# TASK UPDATE VIEW
@login_required
def task_update(request, task_id):
    # Retrieve the record to edit:
    task = get_object_or_404(Task, pk=task_id, owner=request.user)

    if request.method == "POST":
        # Bind the submitted values to the existing record on POST:
        form = TaskForm(request.POST, instance=task)

        # Validate and update the record:
        if form.is_valid():
            form.save()

            messages.success(request, "Task updated succesfully.")

            # Redirect to the updated task's detail page:
            return redirect(
                "tasks:task_detail",
                task_id=task.id
            )
    else:
        # Populate the form with existing values on GET:
        form = TaskForm(instance=task)

    context = {
        "form": form,
        "page_title": "Edit Task",
        "button_text": "Save Changes"
    }

    return render(
        request,
        "tasks/task_form.html",
        context
    )


# TASK DELETE
# @require_http_methods HTTP method decorator
# This decorator restricts which HTTP methods the view accepts.
@login_required
@require_http_methods(["GET", "POST"])
def task_delete(request, task_id):
    task = get_object_or_404(Task, pk=task_id, owner=request.user)

    if request.method == "POST":
        task.delete()

        messages.success(request, "Task deleted succesfully.")

        return redirect("tasks:dashboard")

    context = {
        "task": task
    }

    return render(
        request,
        "tasks/task_confirm_delete.html",
        context
    )

# TOGGLE TASK COMPLETION
# Restrict the endpoint to POST
@login_required
@require_POST
def task_toggle(request, task_id):
    task = get_object_or_404(Task, pk=task_id, owner=request.user)

    # Reverse completion status
    task.completed = not task.completed

    # Restrict update to completed field
    task.save(update_fields=["completed"])

    status = "completed" if task.completed else "pending"

    messages.success(request, f"Task marked as {status}.")

    return redirect("tasks:dashboard")


@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, pk=task_id, owner=request.user)

    context = {
        "task": task
    }

    return render(request, "tasks/task_detail.html", context)


def request_info(request):
    return HttpResponse(f"Request method: {request.method}")


def greet(request):
    # request.GET - contains the query parameters
    # get(key, default_value) - gets the name parameter, otherwise "Guest"
    name = request.GET.get("name", "Guest")

    return HttpResponse(
        f"Hello, {name}!",
        content_type="text/plain"
    )


# This takes in a default id of 1
@api_login_required # The custom decorator
def task_api(request, task_id=1):
    try:
        task = Task.objects.get(
            pk=task_id, 
            owner=request.user
        )

    # Use except to return custom JSON error instead of HTML 404 page
    except Task.DoesNotExist:
        return JsonResponse(
            {"error": "Task not found"},
            status=404
        )

    task_data = {
        "id": task.id,
        "title": task.title,
        "priority": task.priority,
        "completed": task.completed
    }

    # Return python dictionary data
    return JsonResponse(task_data)


@api_login_required # The custom decorator
def tasks_api(request):
    # Task.objects.order_by("id") returns a QuerySet
    # values() method produces a QuerySet whose results are 
    # dictionaries rather than model instances
    tasks = Task.objects.filter(
        owner=request.user
    ).order_by("id").values(
        "id",
        "title",
        "priority",
        "completed"
    )

    # Return python dictionary list data
    return JsonResponse(list(tasks), safe=False)


# HTTP Status Codes
def task_not_found(request):
    return JsonResponse(
        {"error": "Task not found"},
        status=404
    )

@api_login_required # Custom decorator
def dashboard_api(request):
    statistics = get_task_statistics(request.user)

    dashboard_data = {
        "app_name": "TaskFlow",
        **statistics
    }

    return JsonResponse(dashboard_data)