from django import forms
from django.forms import inlineformset_factory
from .models import Invoice, InvoiceItem


class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['client', 'date', 'due_date',]
        
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }

InvoiceItemFormset = inlineformset_factory(
    Invoice, 
    InvoiceItem, 
    fields=['product', 'quantity', 'price'], 
    extra=1, 
    can_delete=True)

        

