from django.shortcuts import render
from .models import Student

def home(request):
    return render(request, 'index.html')
def register(request):

    if request.method == "POST":

        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')

        Student.objects.create(
            name=name,
            age=age,
            email=email
        )

        return render(request, 'register.html',
                      {'message': 'Student Registered Successfully!'})

    return render(request, 'register.html')