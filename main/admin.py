from django.contrib import admin
from .models import DonationInterest, ContactMessage

@admin.register(DonationInterest)
class DonationInterestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'donation_type', 'created_at')
    list_filter = ('donation_type', 'created_at')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    list_filter = ('created_at',)