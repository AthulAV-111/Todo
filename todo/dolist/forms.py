from django import forms

from dolist.models import TodoList


class TodoForm(forms.ModelForm):
    class Meta:
        model=TodoList
        fields=['title','description','due_date']


class EditTodoForm(forms.ModelForm):
    class Meta:
        model = TodoList
        fields = ['title', 'description', 'due_date', 'is_complete']
        widgets = {
            'is_complete': forms.RadioSelect(choices=[(True, 'Yes'), (False, 'No')])
        }


