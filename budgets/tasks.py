from celery import shared_task
from django.utils import timezone
from .models import Campaign
from .services import is_within_dayparting

@shared_task
def reset_daily_spend() -> None:
    for campaign in Campaign.objects.all():
        campaign.daily_spend = 0
        # Reactivate if monthly budget not exceeded
        if campaign.monthly_spend < campaign.brand.monthly_budget:
            campaign.is_active = True
        campaign.save()

@shared_task
def reset_monthly_spend() -> None:
    for campaign in Campaign.objects.all():
        campaign.monthly_spend = 0
        campaign.is_active = True
        campaign.save()

@shared_task
def enforce_budgets_and_dayparting() -> None:
    now_hour = timezone.now().hour
    for campaign in Campaign.objects.all():
        if (
            campaign.daily_spend > campaign.brand.daily_budget
            or campaign.monthly_spend > campaign.brand.monthly_budget
            or not is_within_dayparting(campaign, now_hour)
        ):
            campaign.is_active = False
        else:
            campaign.is_active = True
        campaign.save()
