from django.contrib import admin
from .models import Opportunity
# Register your models here.

@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = ("title","opportunity_type","location","deadline","is_active")
    list_filter=("opportunity_type","is_active")
    search_fields=("title","location")
