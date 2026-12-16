from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import ProcessingJob
from .serializers import BatchSerializer, ProcessingJobSerializer
from .tasks import process_batch
@api_view(['GET','POST'])
def jobs(request):
    if request.method=='GET':
        return Response(ProcessingJobSerializer(ProcessingJob.objects.order_by('-created_at')[:20],many=True).data)
    serializer=BatchSerializer(data=request.data); serializer.is_valid(raise_exception=True)
    job=ProcessingJob.objects.create(status='queued')
    process_batch.delay(serializer.validated_data['records'], job.id)
    return Response(ProcessingJobSerializer(job).data,status=201)
