from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        # Specifies which database model the form represents.
        model = Task

        # Explicitly specifies which model fields the user can enter.
        fields = ["title", "description", "priority"]

    # Custom server-side form validation
    def clean_title(self):
        # self.cleaned_data = Contains processed form data
        # strip() = Removes surrounding whitespace
        title = self.cleaned_data["title"].strip()

        if len(title) < 3:
            # Invalidates the field and provides an error message
            raise forms.ValidationError(
                "Task title must contain at least 3 characters."
            )

        # Returns the validated value
        return title