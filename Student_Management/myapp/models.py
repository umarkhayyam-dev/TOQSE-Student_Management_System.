from django.db import models

# Create your models here.
class StudentDB(models.Model):
    name = models.CharField(max_length=100,null=True,blank=True)
    age = models.IntegerField(null=True,blank=True)
    course = models.CharField(max_length=100,null=True,blank=True)
    email = models.EmailField(null=True,blank=True)
    phone = models.CharField(max_length=100,null=True,blank=True)

class ContactsDB(models.Model):
    contact_name=models.CharField(max_length=100,null=True,blank=True)
    contact_number=models.IntegerField(null=True,blank=True)
