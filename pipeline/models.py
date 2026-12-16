from django.db import models
class ProcessingJob(models.Model):
    status=models.CharField(max_length=32,default='pending')
    total_records=models.IntegerField(default=0)
    total_amount=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    summary=models.JSONField(default=dict)
    created_at=models.DateTimeField(auto_now_add=True)
