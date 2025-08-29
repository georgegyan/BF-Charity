from django.db import models

class DonationInterest(models.Model):
    DONATION_TYPES = [
        ('money', 'Financial Donation'),
        ('goods', 'Goods/Items'),
        ('time', 'Volunteer Time'),
        ('other', 'Other Support'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    donation_type = models.CharField(max_length=20, choices=DONATION_TYPES)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.donation_type}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.subject}"