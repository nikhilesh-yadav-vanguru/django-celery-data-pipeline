from rest_framework import serializers
from .models import ProcessingJob
class ProcessingJobSerializer(serializers.ModelSerializer):
    class Meta:
        model=ProcessingJob
        fields=['id','status','total_records','total_amount','summary','created_at']
class BatchSerializer(serializers.Serializer):
    records=serializers.ListField(child=serializers.DictField())
