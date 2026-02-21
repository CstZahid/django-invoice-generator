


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
def invoice_create(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        formset = InvoiceItemFormset(request.POST)

        
        if form.is_valid() and formset.is_valid():

            invoice = form.save(commit=False)
            invoice.user = request.user
            invoice.save()

            formset.instance = invoice
            formset.save()

            return redirect('invoice_detail', pk=invoice.pk)
    else:
        form = InvoiceForm()
        formset = InvoiceItemFormset()

    return render(request, 'invoices/invoice_form.html', {
        'form': form, 
        'formset': formset
        })


def invoice_list(request):
    invoices = Invoice.objects.all()
    return render(request, 'invoices/invoice_list.html', {'invoices': invoices})


def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, 'invoices/invoice_detail.html', {'invoice': invoice})

    



        

