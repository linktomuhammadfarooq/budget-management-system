from .models import Campaign, Spend
from django.utils import timezone
from typing import Optional

def record_spend(campaign: Campaign, amount: float) -> None:
    today = timezone.now().date()
    Spend.objects.create(campaign=campaign, amount=amount, date=today)
    campaign.daily_spend += amount
    campaign.monthly_spend += amount
    campaign.save()
    enforce_budget(campaign)

def enforce_budget(campaign: Campaign) -> None:
    if (campaign.daily_spend > campaign.brand.daily_budget or
        campaign.monthly_spend > campaign.brand.monthly_budget):
        campaign.is_active = False
    campaign.save()

def is_within_dayparting(campaign: Campaign, hour: int) -> bool:
    start = campaign.dayparting_start_hour
    end = campaign.dayparting_end_hour
    if start is None or end is None:
        return True
    return start <= hour < end
