from django import forms
from .models import Department,Employees_list

class EmployeeForm(forms.ModelForm):
    class meta :
        fields = [
            "name",
            "email",
            "phone",
            "salary",
            "age",
            "joining_date",
            "department",
        ]

        widgets= {


            "joining_date": forms.DateInput(attrs={"type": "date"}
                                            )
        }