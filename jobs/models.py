from django.db import models
class Opportunity(models.Model):
    class OpportunityType(models.TextChoices):
        JOB = "Job","job"
        INTERNSHIP = "internship","Internship"

    title = models.CharField(max_length=200)
    opportunity_type = models.CharField(
        max_length=20,
        choices=OpportunityType.choices,
        default = OpportunityType.INTERNSHIP,
    )

    description = models.TextField()
    salary_info = models.CharField(max_length = 6, blank="True")
    location = models.CharField(max_length=100)
    deadline = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title
