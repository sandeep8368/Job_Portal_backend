from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import jobModel
from .serializers import JobSerializer
from rest_framework.parsers import MultiPartParser, FormParser


# List all jobs + Create job
class JobListCreateAPIView(ListCreateAPIView):
    queryset = jobModel.objects.all().order_by("-created_at")
    serializer_class = JobSerializer
    parser_classes = (MultiPartParser, FormParser)



# Retrieve, Update, Delete single job
class JobDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = jobModel.objects.all()
    serializer_class = JobSerializer
    parser_classes = (MultiPartParser, FormParser)

    def patch(self, request, *args, **kwargs):
        kwargs["partial"] = True
        return super().patch(request, *args, **kwargs)

    
# Duplicate job
class JobDuplicateAPIView(APIView):

    def post(self, request, pk):
        try:
            job = jobModel.objects.get(pk=pk)
        except jobModel.DoesNotExist:
            return Response(
                {"detail": "Job not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        job.pk = None
        job.save()

        return Response(
            JobSerializer(job).data,
            status=status.HTTP_201_CREATED
        )





class JobAnalyticsAPIView(APIView):
    def get(self, request):
        status_data = (
            jobModel.objects
            .values("status")
            .annotate(count=Count("id"))
        )

        city_data = (
            jobModel.objects
            .values("city")
            .annotate(count=Count("id"))
        )

        state_data = (
            jobModel.objects
            .values("state")
            .annotate(count=Count("id"))
        )

        return Response({
            "status": status_data,
            "city": city_data,
            "state": state_data
        })