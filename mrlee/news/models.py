from django.db import models

# Create your models here.
class breaches(models.Model):
    breach_id = models.CharField('Breach id',max_length=250)
    breach_name = models.CharField('Breach name',max_length=250)
    breach_date = models.DateField(auto_now=False)
    description = models.TextField('Description')
    source = models.CharField('Source',max_length=250)
    record_count = models.CharField('Record count',max_length=250)
    def __str__(self):
        return self.breach_id
    class Meta:
        verbose_name = "breach"
        verbose_name_plural = "breaches"
class records(models.Model):
    record_id = models.CharField('Record id',max_length=250)
    breach_id = models.CharField('Breach id',max_length=250)
    email = models.CharField('Email',max_length=250)
    username = models.CharField('Username',max_length=250)
    phone = models.CharField('Phone',max_length=250)
    password = models.CharField('Password',max_length=250)
    hash = models.CharField('Hash',max_length=250)
    domain = models.CharField('Domain',max_length=250)
    source_dataset = models.CharField('Source dataset',max_length=250)

    def __str__(self):
        return self.record_id
    class Meta:
        verbose_name = "record"
        verbose_name_plural = "records"

