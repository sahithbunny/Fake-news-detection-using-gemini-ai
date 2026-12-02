from django.conf import settings
from django.db import models
class NewsAnalysis(models.Model):
    LABELS=[("likely_credible","Likely credible"),("likely_misleading","Likely misleading"),("inconclusive","Inconclusive")]
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="news_analyses")
    headline=models.CharField(max_length=300)
    article_text=models.TextField()
    source_url=models.URLField(blank=True)
    verdict=models.CharField(max_length=30,choices=LABELS,default="inconclusive")
    confidence=models.PositiveSmallIntegerField(default=0)
    summary=models.TextField(blank=True)
    reasoning=models.TextField(blank=True)
    claims_to_check=models.JSONField(default=list,blank=True)
    verification_steps=models.JSONField(default=list,blank=True)
    limitations=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["-created_at"]
    def __str__(self): return self.headline[:80]
