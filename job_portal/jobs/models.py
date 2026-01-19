from django.db import models

# Create your models here.
class jobModel(models.Model):
    STATUS_CHOICES = [
        ("draft","Draft"),
        ("requested","Requested"),
        ("posted","Posted"),
        ("filled","Filled"),
    ]
    
    CATEGORY_CHOICES = [
        ("full-time","Full-Time"),
        ("part-time","Part-Time"),
        ("intern","Intern"),
    ]
    
    title = models.CharField(max_length=200)
     # multiselect fields
    category = models.JSONField()
    status = models.JSONField()
    
    address = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    
    start_date = models.DateField()
    end_date = models.DateField()
    
    description = models.TextField()
    
    profile_image = models.ImageField(
        upload_to = "job_profiles/",
        null = True,
        blank = True
    )
    
    created_at = models.DateTimeField(auto_now_add = True)
    
    def __str__(self):
        return self.title