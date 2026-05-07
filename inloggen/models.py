from django.db import models


class Inloggen(models.Model):
	name = models.CharField(max_length=150)
	password = models.CharField(max_length=128)
	email = models.EmailField(unique=True)
	last_login_at = models.DateTimeField(null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.name
