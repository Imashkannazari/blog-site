from django.contrib import admin
from blogapp.models import Contact

class ContactAdmin(admin.ModelAdmin):
    date_hierarchy = ('created_date')
    list_display = ('name', 'email', 'created_date')
    list_filter = ('email',)
    search_fields = ['name', 'email']
    
    
admin.site.register(Contact, ContactAdmin)
