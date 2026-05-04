from django.db import models

# Create your models here.49
class Home(models.Model):
    title = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    price = models.IntegerField()
    rating = models.FloatField()
    image = models.ImageField(upload_to='home/')
    
    def __str__(self):
        return self.title
    
    