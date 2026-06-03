from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def add_food(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')
    
        print(name, price)
    
    return render(request, 'add_food.html')

