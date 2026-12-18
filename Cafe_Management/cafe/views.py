from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import MenuItem
from .forms import MenuItemForm


class ItemListView(ListView):
    model = MenuItem
    template_name = 'cafe/item_list.html'
    context_object_name = 'items'


class ItemCreateView(CreateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = 'cafe/item_form.html'
    success_url = reverse_lazy('item_list')


class ItemUpdateView(UpdateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = 'cafe/item_form.html'
    success_url = reverse_lazy('item_list')


class ItemDeleteView(DeleteView):
    model = MenuItem
    template_name = 'cafe/item_delete.html'
    success_url = reverse_lazy('item_list')