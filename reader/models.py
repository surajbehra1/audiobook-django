
# Create your models here.
from django.db import models

class Audiobook(models.Model):
    pdf = models.FileField(upload_to='pdfs/')
    current_page = models.IntegerField(default=0)
    sleep_time = models.IntegerField(default=5)  # minutes
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Audiobook ({self.pdf.name})"
