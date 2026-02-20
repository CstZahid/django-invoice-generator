from django.shortcuts import render


# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.forms import inlineformset_factory
from .models import Invoice, InvoiceItem
from .forms import InvoiceForm, InvoiceItemFormset


InvoiceItemFormset = inlineformset_factory(
    Invoice, 
    InvoiceItem,
    fields=['product', 'quantity', 'price'],
    extra=1,
    can_delete=True
)

def invoice_list(request):
    invoices = Invoice.objects.all()
    return render(request, 'invoices/invoice_list.html', {'invoices': invoices})


def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, 'invoices/invoice_detail.html', {'invoice': invoice})


def invoice_create(request):
    form = InvoiceForm(request.POST or None)
    formset = InvoiceItemFormset(request.POST or None)

    if request.method == 'POST':
        if form.is_valid() and formset.is_valid():
            invoice = form.save()
            formset.instance = invoice
            formset.save()
            return redirect('invoice_detail', pk=invoice.pk)

    return render(request, 'invoices/invoice_form.html', {
        'form': form,
        'formset': formset
    })
    





def invoice_create(request):
    form = InvoiceForm(request.POST or None)
    formset = InvoiceItemFormset(request.POST or None)


    if request.method == 'POST':
        if form.is_valid() and formset.is_valid():
            invoice = form.save(commit=False)
            invoice.user = request.user
            invoice.save()
            formset.instance = invoice
            formset.save()
            return redirect('invoice_detail', pk=invoice.pk)
        
    return render(request, 'invoices/invoice_form.html', {'form': form, 'formset': formset})



        

