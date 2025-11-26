from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm

def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thankyou')
    else:
        form = CustomUserCreationForm()

    context = {
        'form': form
    }
    return render(request, 'users/register.html', context)

def thankyou(request):
    return render(request, 'users/thankyou.html')
