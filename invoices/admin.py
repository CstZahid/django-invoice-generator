from django.contrib import admin

# Register your models here.
from .models import Client, Product, Invoice, InvoiceItem, CompanyProfile

class InvoiceItemInline(admin.TabularInline):
    model = InvoiceItem
    extra = 1

class InvoiceAdmin(admin.ModelAdmin):
    inlines = [InvoiceItemInline]



admin.site.register(Client)
admin.site.register(Product)
admin.site.register(Invoice)
admin.site.register(InvoiceItem)
admin.site.register(CompanyProfile) 