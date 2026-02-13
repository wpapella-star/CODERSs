from django.db import models

class Certificate(models.Model):
    certificate_number = models.CharField(max_length=50, unique=True)
    first_name = models.CharField(max_length=100)
    sur_name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    issued_date = models.DateField()

    def __str__(self):
        return self.certificate_number
