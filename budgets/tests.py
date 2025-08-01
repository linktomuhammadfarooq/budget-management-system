from django.test import TestCase
from .models import Brand, Campaign
from .services import record_spend, is_within_dayparting

class BudgetTestCase(TestCase):
    def setUp(self):
        brand = Brand.objects.create(name='TestBrand', daily_budget=100, monthly_budget=500)
        self.campaign = Campaign.objects.create(brand=brand, name="TestCampaign", daily_spend=0, monthly_spend=0,
                                                dayparting_start_hour=9, dayparting_end_hour=18)
    def test_spend_pause(self):
        record_spend(self.campaign, 200)
        self.campaign.refresh_from_db()
        self.assertFalse(self.campaign.is_active)
    def test_dayparting(self):
        self.assertTrue(is_within_dayparting(self.campaign, 10))
        self.assertFalse(is_within_dayparting(self.campaign, 20))
