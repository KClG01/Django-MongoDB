from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField


class Student(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    stt = models.IntegerField()
    username = models.CharField(max_length=150)
    student_id = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = "Users"
        ordering = ["stt"]
        managed = False

    def __str__(self):
        return f"{self.student_id} - {self.username}"
