from django.db import models

from django.db import models

class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()


class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    subjects = models.ForeignKey(
        Subject, 
        m_delete=models.set_null,
        null=True,
        related_name='teachers'
    )