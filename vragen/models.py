from django.db import models

# Create your models here.
from django.db import models


class inloggen(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")


class naam(models.Model):
    question = models.ForeignKey(inloggen, on_delete=models.CASCADE)
    naam_text = models.CharField(max_length=200)

class wachtword(models.Model):
    question = models.ForeignKey(inloggen, on_delete=models.CASCADE)
    wachtwoord_text = models.CharField(max_length=200)

class email(models.Model):
    question = models.ForeignKey(inloggen, on_delete=models.CASCADE)
    email_text = models.CharField(max_length=200)

    
    