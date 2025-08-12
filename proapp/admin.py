from django.contrib import admin
from .models import *

# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = ('ad_num', 'name')       #To display data as adnum and name in admin interface (optional)
    search_fields = ('ad_num', 'name')      #To put a search bar for adnum/name in admin interface
    list_filter = ('name', 'ad_num')        #To put a Filter option in admin interface

admin.site.register(Student, StudentAdmin)        #To register Student table from models to admin
