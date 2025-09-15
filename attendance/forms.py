from django import forms
from .models import StudentAttendance

class StudentAttendanceForm(forms.ModelForm):
    class Meta:
        model = StudentAttendance
        fields = ['name', 'student_id', 'is_present', 'date']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'})
        }
