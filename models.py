from django.db import models
from django.contrib.auth.models import User

class PolicyRule(models.Model):
    role = models.CharField(max_length=100)  
    endpoint = models.CharField(max_length=200)
    method = models.CharField(max_length=10)
    allowed = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.role} → {self.method} {self.endpoint} = {self.allowed}"
