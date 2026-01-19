from django.urls import path
from .views import (
    JobListCreateAPIView,
    JobDetailAPIView,
    JobDuplicateAPIView,
    JobAnalyticsAPIView
)

urlpatterns = [
    path('jobs/', JobListCreateAPIView.as_view(), name='job-list-create'),
    path('jobs/<int:pk>/', JobDetailAPIView.as_view(), name='job-detail'),
    path('jobs/<int:pk>/duplicate/', JobDuplicateAPIView.as_view(), name='job-duplicate'),
    path("jobs/analytics/", JobAnalyticsAPIView.as_view()),


]

