from django.db import models

class KPAForm(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    feedback = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
