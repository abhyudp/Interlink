from django.db import models
from django import forms
from django.contrib.auth.models import User


class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description']




class ContactForm(forms.Form):
    username = forms.CharField(max_length=150)