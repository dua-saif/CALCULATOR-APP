from django import forms

class BMIForm(forms.Form):
    height = forms.FloatField(label='Height (in meters)', min_value=0.5, max_value=3.0)
    weight = forms.FloatField(label='Weight (in kg)', min_value=10, max_value=300)
