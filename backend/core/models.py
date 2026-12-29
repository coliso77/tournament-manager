from django.db import models

# Create your models here.
class Tournament(models.model):
    name = models.CharField(max_length=150)

    rules = models.TextField(blank=True)
    points_per_win = models.IntegerField(default=3)
    points_per_tie = models.IntegerField(default=1)
    points_per_loss = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name