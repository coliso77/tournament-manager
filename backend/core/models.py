from django.db import models

# Create your models here.
class Tournament(models.Model):
    # Holds the tournament event, its rules, lifecycle, and integration settings

    # Identity
    name = models.CharField(max_length=150)

    slug = models.SlugField(max_length=140, unique=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    # Format
    class Format(models.TextChoices):
        BRACKET_1 = "bracket_single", "Single Round Elimination Bracket"
        BRACKET_2 = "bracket_double", "Double Round Elimination Bracket"
        BRACKET_L = "bracket_losers", "Single Round Elimination Bracket with Losers Bracket"

        LEAGUE_R = "league_round_robin", "Round Robin"
        LEAGUE_S = "league_swiss_systems", "Swiss System"
        LEAGUE_L = "league_ladder", "Ladder"

        HYBRID = "hybrid", "Hybrid"
    format = models.CharField(
        max_length=50,
        choices=Format,
        default=Format.BRACKET_1
    )

    # Scoring    
    points_per_win = models.IntegerField(default=3)
    points_per_tie = models.IntegerField(default=1)
    points_per_loss = models.IntegerField(default=0)
    points_per_otl = models.IntegerField(default=0)

    # For random owner notes
    custom_fields = models.JSONField(default=dict, blank=True)

    # TODO
    # Add Owner account
    # Status
    # Player Drafts
    # Communications... maybe through Discord???
    # Archiving and deletion
    # Scheduling

    def __str__(self):
        return f"{self.name}: {self.format}"
    
class Team(models.Model):
    # Stores entrant itdentity for tournaments

    # Identity
    name = models.CharField(max_length=150)

    slug = models.SlugField(max_length=140, unique=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    # For random owner notes
    custom_fields = models.JSONField(default=dict, blank=True)

    # TODO
    # Code / Login
    # Communication handle

    def __str__(self):
        return f"Team: {self.name}"

class TournamentEntry(models.Model):
    # Connect a team to a tournament

    # Team and Tournament
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE, related_name="entries")
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="tournament_entries")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["tournament", "team"], name="unique_team_per_tournament"),
        ]

    score = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.tournament.name}: {self.team.name}"

class Stage(models.Model):
    # Breaks a tournament down

    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE, related_name="stages")

    class StageType(models.TextChoices):
        GROUP = "group", "Group",
        BRACKET = "bracket", "Bracket"

    # TODO
    # Add functionality for tracking everything

class Bracket(models.Model):
    # Data for a bracket stage in a tournament

    stage = models.ForeignKey(Stage, on_delete=models.CASCADE, related_name="bracket")
    
    # TODO
    # Add bracket functionality

class Group(models.Model):
    # Data for a group stage in a tournament

    stage = models.ForeignKey(Stage, on_delete=models.CASCADE, related_name="group")
    
    # TODO
    # Add bracket functionality

class Game(models.Model):
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE, related_name="games")
    stage = models.ForeignKey(Stage, on_delete=models.CASCADE, related_name="games")
    bracket = models.ForeignKey(Bracket, on_delete=models.CASCADE, related_name="games", blank=True, null=True)
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="games", blank=True, null=True)

    # TODO
    # Add bracket coordinates
    # Add routing (where winner/loser goes)
    # Scores and updating
    # Teams
    # Overrid by admin?

class GameScore(models.Model):
    # Stores the scores of a game for each team
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="game_scores")
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name="scores")
