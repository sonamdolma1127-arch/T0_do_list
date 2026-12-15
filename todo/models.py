from django.db import models

class Week(models. Model):
    task= models.CharField(max_length=100)
    date= models.DateField(auto_now_add=True)
    COMPLETE_CHOICES=[
        ('complete','complete'),
        ('incomplete','incomplete'),
    ]
    complete=models.CharField(
        choices=COMPLETE_CHOICES,
        max_length=20,
        default='incomplete',
    )
    PRIORITY_CHOICES=[
        ('high','high'),
        ('medium','medium'),
        ('low','low'),
    ]
    priority=models.CharField(
        choices=PRIORITY_CHOICES,
        default='low',
        max_length=30,
    )

    def __str__(self):
        return self.task