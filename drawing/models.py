from django.db import models
from django.contrib.auth.models import User

class Drawing(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    image = models.ImageField(upload_to='drawings/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Drawing {self.id} by {self.user}" if self.user else f"Drawing {self.id} (guest)"
