from django.db import models

# Create your models here.
from django.utils import timezone
from typing import Optional

class Brand(models.Model):
    name: str = models.CharField(max_length=255, unique=True)
    daily_budget: float = models.FloatField()
    monthly_budget: float = models.FloatField()

    def __str__(self) -> str:
        return self.name

class Campaign(models.Model):
    brand: Brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="campaigns")
    name: str = models.CharField(max_length=255)
    is_active: bool = models.BooleanField(default=True)
    daily_spend: float = models.FloatField(default=0)
    monthly_spend: float = models.FloatField(default=0)
    dayparting_start_hour: Optional[int] = models.PositiveSmallIntegerField(null=True, blank=True) # 0-23
    dayparting_end_hour: Optional[int] = models.PositiveSmallIntegerField(null=True, blank=True)   # 0-23

    def __str__(self) -> str:
        return self.name

class Spend(models.Model):
    campaign: Campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name="spends")
    date: models.DateField = models.DateField(default=timezone.now)
    amount: float = models.FloatField()

    def __str__(self) -> str:
        return f"{self.campaign} - {self.amount} on {self.date}"
