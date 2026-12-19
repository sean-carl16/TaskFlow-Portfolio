from django.contrib import admin
from .models import Task

# Python decorator
# A decorator applies additional functionality to a function or class.
@admin.register(Task)
# This class inherits Django's administration functionality and allows us 
# to customize how our model appears in the admin interface.
class TaskAdmin(admin.ModelAdmin):
    
    # Specifies columns displayed in the record list.
    list_display = (
        "id",
        "title",
        "owner",
        "priority",
        "completed",
        "created_at"
    )

    # Adds sidebar filtering options.
    list_filter = (
        "priority",
        "completed"
    )

    # Specifies fields used by the search feature.
    search_fields = (
        "title",
        "description"
    )

    # Specifies the default record sorting.
    ordering = ("-created_at",)