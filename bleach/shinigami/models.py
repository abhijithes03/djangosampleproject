from django.db import models



# Create your models here.

class data(models.Model):
    firstname=models.CharField(max_length=100)
    lastname=models.CharField(max_length=100)
    gender_choice=[('M','male'),('F','female'),('O','others')]
    gender=models.CharField(max_length=1,choices=gender_choice)
    age=models.IntegerField()
   
    photo=models.FileField(upload_to='media',null=True,blank=True)
    
    
    
    