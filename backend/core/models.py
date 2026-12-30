from django.db import models

# Create your models here.
class Tournament(models.Model):
    name = models.CharField(max_length=150)

    rules = models.TextField(blank=True)
    points_per_win = models.IntegerField(default=3)
    points_per_tie = models.IntegerField(default=1)
    points_per_loss = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    structure = models.CharField(default="bracket-single")

    def __str__(self):
        return self.name
    
class Team(models.Model):
    tournament = models.ForeignKey(
        Tournament,
        on_delete=models.CASCADE,
        related_name="teams"
    )
    name = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["tournament", "name"],
                name="unique_team_per_tournament",
            )
        ]

    def __str__(self):
        return f"{self.name} ({self.tournament.name})"