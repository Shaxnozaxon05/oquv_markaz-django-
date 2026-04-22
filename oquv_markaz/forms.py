from django import forms
from django.forms import Form

from curse.models import Course


class CourseForms(forms.ModelForm):
    class Meta:
        model=Course
        fields=[
            'name',
            'description',
        ]

class CourseForm(Form):
    name = forms.CharField(max_length=100)
    description = forms.TextField(blank=True)

    def save(self,**cleaned_data):
        name=self.cleaned_data.get('name')
        description=self.cleaned_data.get('description')
        return Course.objects.create(
            name=name,
            description=description,
        )


class CourseForms:
    def is_valid(self):
        pass

    def save(self):
        pass

