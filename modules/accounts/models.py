from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "admin"
        HR = "HR", "HR"
        EMPLOYEE = "EMPLOYEE", "Employee"
        
    email = models.EmailField(
        unique=True,
        blank=False
    )
    
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.EMPLOYEE
    )
    
    def __str__(self):
        return f"{self.username} - {self.role}"