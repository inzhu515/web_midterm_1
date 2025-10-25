from django import forms
from django.core.validators import MinValueValidator, MaxValueValidator
import datetime

def current_year():
    return datetime.date.today().year

class ResumeForm(forms.Form):
    first_name = forms.CharField(label="First Name", max_length=100)
    middle_name = forms.CharField(label="Middle Name", max_length=100, required=False)
    last_name = forms.CharField(label="Last Name", max_length=100)
    email = forms.EmailField(label="Email Address")
    phone = forms.CharField(label="Phone Number", max_length=20)

    university = forms.CharField(label="University/College", max_length=200)
    degree = forms.CharField(label="Degree", max_length=200)

    # --- IMPROVEMENT: ADDED VALIDATORS FOR A REALISTIC YEAR RANGE ---
    graduation_year = forms.IntegerField(
        label="Graduation Year",
        validators=[
            MinValueValidator(1950),
            MaxValueValidator(current_year() + 10) # ALLOW UP TO 10 YEARS IN THE FUTURE
        ]
    )

    # --- IMPROVEMENT: ADDED HELP_TEXT FOR BETTER UX ---
    experience = forms.CharField(
        label="Work Experience",
        widget=forms.Textarea(attrs={'rows': 10}),
        help_text="Enter each position or responsibility on a new line."
    )
    skills = forms.CharField(
        label="Skills",
        widget=forms.Textarea(attrs={'rows': 5}),
        help_text="Enter each skill on a new line."
    )
