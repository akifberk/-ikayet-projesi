from django.db import models

class Complaint(models.Model):
    CATEGORY_CHOICES = [
        ('road', 'Yol Problemi'),
        ('trash', 'Çöp / Temizlik'),
        ('water', 'Su Kaçağı'),
        ('traffic', 'Trafik Sorunu'),
        ('electric', 'Elektrik Arızası'),
        ('security', 'Güvenlik Sorunu'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Beklemede'),
        ('solved', 'Çözüldü'),
    ]

    image = models.ImageField(upload_to='complaints/')
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    latitude = models.FloatField()
    longitude = models.FloatField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.get_category_display()