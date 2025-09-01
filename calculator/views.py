from django.shortcuts import render, redirect
from .forms import BMIForm

def bmi_form(request):
    print(f"Request method: {request.method}")

    if request.method == 'POST':
        print("Processing POST")
        form = BMIForm(request.POST)
        if form.is_valid():
            print("Form valid")
            height = form.cleaned_data['height']
            weight = form.cleaned_data['weight']
            bmi = round(weight / (height ** 2), 2)
            print(f"Calculated BMI: {bmi}")

            if bmi < 18.5:
                category = 'Underweight'
            elif 18.5 <= bmi < 24.9:
                category = 'Normal weight'
            elif 25 <= bmi < 29.9:
                category = 'Overweight'
            else:
                category = 'Obesity'
            print(f"Category: {category}")

            # Save BMI & category in session for GET request
            request.session['bmi'] = bmi
            request.session['category'] = category

            # Redirect to GET view to prevent resubmission & recursion
            return redirect('bmi_form')

    else:
        print("Processing GET")
        form = BMIForm()
        bmi = request.session.pop('bmi', None)
        category = request.session.pop('category', None)
        print(f"Session bmi: {bmi}, category: {category}")

    return render(request, 'calculator/bmi_form.html', {
        'form': form,
        'bmi': bmi,
        'category': category,
    })
