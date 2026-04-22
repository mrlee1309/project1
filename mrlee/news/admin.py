from django.contrib import admin
from .models import Artiles,breaches,records
from import_export.admin import ImportExportModelAdmin


# Register your models here.

admin.site.register(Artiles)
admin.site.register(breaches)
admin.site.register(records,ImportExportModelAdmin)