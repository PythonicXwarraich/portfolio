from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'myapp'  # This should match your Supabase table name



# models.py
from django.db import models
from cloudinary_storage.storage import MediaCloudinaryStorage

class Project(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(
        upload_to='portfolio/',
        storage=MediaCloudinaryStorage()  # Cloudinary-specific storage
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    



from django.db import models
from cloudinary.models import CloudinaryField

class ProjectDetail(models.Model):
    title = models.CharField(max_length=100)
    short_description = models.TextField()
    live_link = models.URLField()
    main_image = CloudinaryField('image')
    
    def __str__(self):
        return self.title

class OverviewIcon(models.Model):
    project = models.ForeignKey(ProjectDetail, on_delete=models.CASCADE, related_name='overview_icons')
    icon_class = models.CharField(max_length=50)  # Font Awesome class
    title = models.CharField(max_length=100)
    description = models.TextField()
    
    def __str__(self):
        return f"{self.project.title} - {self.title}"

class KeyFeature(models.Model):
    project = models.ForeignKey(ProjectDetail, on_delete=models.CASCADE, related_name='key_features')
    icon_class = models.CharField(max_length=50)  # Font Awesome class
    icon_gradient_from = models.CharField(max_length=50, default="cyan-500")
    icon_gradient_to = models.CharField(max_length=50, default="emerald-500")
    title = models.CharField(max_length=100)
    description = models.TextField()
    
    def __str__(self):
        return f"{self.project.title} - {self.title}"

class KeyFeatureItem(models.Model):
    feature = models.ForeignKey(KeyFeature, on_delete=models.CASCADE, related_name='feature_items')
    item_text = models.CharField(max_length=200)
    
    def __str__(self):
        return f"{self.feature.title} - {self.item_text}"

class Screenshot(models.Model):
    project = models.ForeignKey(ProjectDetail, on_delete=models.CASCADE, related_name='screenshots')
    image = CloudinaryField('image')
    title = models.CharField(max_length=100)
    description = models.TextField()
    
    def __str__(self):
        return f"{self.project.title} - {self.title}"

class ScreenshotTag(models.Model):
    screenshot = models.ForeignKey(Screenshot, on_delete=models.CASCADE, related_name='tags')
    tag_text = models.CharField(max_length=50)
    tag_color = models.CharField(max_length=50, default="cyan-400")
    
    def __str__(self):
        return f"{self.screenshot.title} - {self.tag_text}"

class Technology(models.Model):
    project = models.ForeignKey(ProjectDetail, on_delete=models.CASCADE, related_name='technologies')
    icon_class = models.CharField(max_length=50)  # Font Awesome or Devicon class
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    icon_color = models.CharField(max_length=50, default="gray-400")
    
    def __str__(self):
        return f"{self.project.title} - {self.title}"
    



from django.db import models

class Review(models.Model):
    PROJECT_TYPES = [
        ('', 'Select Project Type'),
        ('basic', 'Basic Website (5 pages)'),
        ('professional', 'Professional Website (10 pages)'),
        ('enterprise', 'Enterprise Solution'),
        ('ecommerce', 'E-commerce Platform'),
        ('custom', 'Custom Application'),
    ]
    
    EXCELLENCE_CHOICES = [
        ('communication', 'Clear Communication'),
        ('deadlines', 'Meeting Deadlines'),
        ('technical', 'Technical Quality'),
        ('design', 'Creative Design'),
        ('problem_solving', 'Problem Solving'),
        ('support', 'Post-Launch Support'),
        ('budget', 'Budget Management'),
        ('requirements', 'Understanding Requirements'),
    ]
    
    ADDITIONAL_CHOICES = [
        ('permission', 'Permission to use this review on our website'),
        ('follow_up', 'Open to follow-up questions'),
        ('collaboration', 'Interested in future collaborations'),
        ('recommend', 'Would recommend to others'),
    ]
    
    # Personal Information
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    company = models.CharField(max_length=255, blank=True, null=True)
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPES, blank=True, null=True)
    
    # Ratings
    overall_rating = models.PositiveIntegerField()
    communication = models.PositiveIntegerField()
    technical = models.PositiveIntegerField()
    timeline = models.PositiveIntegerField()
    value = models.PositiveIntegerField()
    support = models.PositiveIntegerField()
    recommend = models.PositiveIntegerField()
    
    # Written Feedback
    written_review = models.TextField()
    areas_for_improvement = models.TextField(blank=True, null=True)
    
    # Checkbox Selections
    excellence_options = models.JSONField(default=list)  # Stores list of selected excellence options
    additional_options = models.JSONField(default=list)  # Stores list of selected additional options
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Review by {self.full_name} - Rating: {self.overall_rating}/5"