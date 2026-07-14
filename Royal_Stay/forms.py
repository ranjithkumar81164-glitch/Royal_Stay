from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):

    class Meta:
        model = Booking

        fields = ["check_in","check_out", "guests",]

        widgets = {"check_in": forms.DateInput(attrs={"type": "date","class": "form-control form-control-lg",}),

            "check_out": forms.DateInput(attrs={"type": "date","class": "form-control form-control-lg",}),

            "guests": forms.NumberInput(
                attrs={"class": "form-control form-control-lg","min": 1,"max": 10,}), }

    def clean(self):

        cleaned_data = super().clean()

        check_in = cleaned_data.get("check_in")
        check_out = cleaned_data.get("check_out")

        if check_in and check_out:

            if check_out <= check_in:

                raise forms.ValidationError(
                    "Check-out date must be after Check-in date."
                )

        return cleaned_data