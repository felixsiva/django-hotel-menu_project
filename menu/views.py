from django.shortcuts import render, redirect, get_object_or_404
from .models import Items

def item_list(request):
    items = Items.objects.all()
    return render(request, 'items.html', {'items': items})


def add_item(request):
    if request.method == "POST":
        name = request.POST['name']
        price = request.POST['price']
        category = request.POST['category']
        Items.objects.create(name=name, price=price, category=category)
        return redirect('/')

    return render(request, 'add_item.html')


def update_item(request, id):
    item = get_object_or_404(Items, id=id)

    if request.method == "POST":
        item.name = request.POST['name']
        item.price = request.POST['price']
        item.category = request.POST['category']
        item.save()
        return redirect('/')

    return render(request, 'update_item.html', {'item': item})


def delete_item(request, id):
    item = get_object_or_404(Items, id=id)
    item.delete()
    return redirect('/')