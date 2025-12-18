'''from django.db import models

# Create your models here.
#from django.db import models

class WasteBin(models.Model):
    bin_id = models.CharField(max_length=10, unique=True)
    location = models.CharField(max_length=100)
    fill_level = models.PositiveIntegerField(default=0)  # 0-100 percentage
    updated_at = models.DateTimeField(auto_now=True)

    def status(self):
        if self.fill_level >= 80:
            return 'Full'
        elif self.fill_level >= 50:
            return 'Half Full'
        return 'Empty'

    def __str__(self):
        return f"{self.bin_id} - {self.location}"'''

'''from django.db import models
from django.utils import timezone
import random
 
class Bin(models.Model):
    bin_id = models.CharField(max_length=20, unique=True)
    location = models.CharField(max_length=100)
    fill_level = models.IntegerField(default=0)
    last_updated = models.DateTimeField(default=timezone.now)

    def predict_fill_days(self):
        # Simple AI simulation: assume 10% fill per day
        remaining = 100 - self.fill_level
        days = remaining // 10
        return days

    def __str__(self):
        return f"{self.bin_id} - {self.location}"

class History(models.Model):
    bin = models.ForeignKey(Bin, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    fill_level = models.IntegerField()

    def __str__(self):
        return f"{self.bin.bin_id} on {self.date}"'''

'''from django.db import models
from django.contrib.auth.models import User

class Bin(models.Model):
    BIN_TYPES = [('Dry','Dry'), ('Wet','Wet'), ('Hazardous','Hazardous')]
    bin_id = models.CharField(max_length=10)
    location = models.CharField(max_length=100)
    fill_level = models.IntegerField(default=0)
    waste_type = models.CharField(max_length=10, choices=BIN_TYPES, default='Dry')
    fill_rate_per_day = models.FloatField(default=10)

    @property
    def predict_fill_days(self):
        if self.fill_level >= 100:
            return 0
        return round((100 - self.fill_level) / self.fill_rate_per_day)

    def __str__(self):
        return self.bin_id

class BinHistory(models.Model):
    bin = models.ForeignKey(Bin, on_delete=models.CASCADE)
    fill_level = models.IntegerField()
    updated_at = models.DateTimeField(auto_now_add=True)

class WasteReport(models.Model):
    image = models.ImageField(upload_to='waste_photos/')
    location = models.CharField(max_length=100)
    reported_at = models.DateTimeField(auto_now_add=True)'''


'''from django.db import models
from django.utils import timezone

class Bin(models.Model):
    bin_id = models.CharField(max_length=20, unique=True)
    location = models.CharField(max_length=100)
    fill_level = models.IntegerField(default=0)
    waste_type = models.CharField(max_length=50, default='General')
    last_cleaned = models.DateTimeField(null=True, blank=True)
    score = models.IntegerField(default=0)  # Rewards/Penalty score

    def __str__(self):
        return f"{self.bin_id} - {self.location}"

    def update_score(self):
        """Update reward/penalty based on fill level"""
        if self.fill_level < 40:
            self.score += 5  # reward
        elif self.fill_level > 90:
            self.score -= 5  # penalty
        else:
            self.score += 1  # neutral
        self.save()

class WasteReport(models.Model):
    location = models.CharField(max_length=100)
    waste_type = models.CharField(max_length=50)
    image = models.ImageField(upload_to='reports/')
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.location} - {self.waste_type}"'''

from django.db import models
from django.utils import timezone

class Bin(models.Model):
    BIN_TYPES = [('Dry', 'Dry'), ('Wet', 'Wet'), ('Hazardous', 'Hazardous')]
    bin_id = models.CharField(max_length=20, unique=True)
    location = models.CharField(max_length=120)
    fill_level = models.IntegerField(default=0)  # 0-100
    waste_type = models.CharField(max_length=20, choices=BIN_TYPES, default='Dry')
    fill_rate_per_day = models.FloatField(default=10.0)  # used for simple prediction
    last_cleaned = models.DateTimeField(null=True, blank=True)
    score = models.IntegerField(default=0)  # rewards/penalties

    def __str__(self):
        return f"{self.bin_id} - {self.location}"

    @property
    def predict_fill_days(self):
        """Simple linear prediction (can be replaced by ML later)."""
        if self.fill_level >= 100:
            return 0
        rate = self.fill_rate_per_day if self.fill_rate_per_day > 0 else 1
        remaining = 100 - self.fill_level
        return max(0, round(remaining / rate))

    def update_score(self):
        """Simple scoring logic; tweak rules as required."""
        # simple example: reward for low fill, penalty for very high fill
        if self.fill_level < 40:
            self.score += 5
        elif self.fill_level > 90:
            self.score -= 5
        else:
            self.score += 1
        # keep score reasonable bounds
        if self.score > 1000:
            self.score = 1000
        if self.score < -1000:
            self.score = -1000
        self.save()


class BinHistory(models.Model):
    bin = models.ForeignKey(Bin, on_delete=models.CASCADE, related_name='history')
    fill_level = models.IntegerField()
    score = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.bin.bin_id} @ {self.updated_at:%Y-%m-%d %H:%M} -> {self.fill_level}%"


class WasteReport(models.Model):
    location = models.CharField(max_length=120)
    waste_type = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to='reports/')
    date = models.DateTimeField(auto_now_add=True)
    resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"Report @ {self.location} on {self.date:%Y-%m-%d %H:%M}"


