from django.shorcuts import render
from django.contrib import messages

from .forms import ApplicationForm
from .models import Form


def index(request):  # это параметр
    form = ApplicationForm(request.POST)
    if form.is_valid():
        first_name = form.cleaned_data.get("first_name")
        last_name = form.cleaned_data.get("last_name")
        email = form.cleande_data.get("email")
        date = form.cleaned_data.get("date")
        occupation = form.cleaned_data.get("occupation")

        Form.object.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            date=date,
            occupation=occupation
        )
        messages.success(request=request, message=f"Job application is great add for {first_name}")
        print(f"{first_name} {last_name} {email} {date} {occupation}")
    return render(request=request, template_name="main.html")