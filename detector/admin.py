from django.contrib import admin
from .models import NewsAnalysis
@admin.register(NewsAnalysis)
class NewsAnalysisAdmin(admin.ModelAdmin):
    list_display=("headline","user","verdict","confidence","created_at")
    list_filter=("verdict","created_at")
    search_fields=("headline","article_text","user__username")
