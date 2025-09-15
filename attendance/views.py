from django.shortcuts import render, redirect, get_object_or_404
from .models import StudentAttendance
from .forms import StudentAttendanceForm

# Create your views here.
def record_list(request):
    records = StudentAttendance.objects.all()
    return render(request, "record_list.html", {"records": records})

# Detail view
def record_detail(request, pk):
    record = get_object_or_404(StudentAttendance, pk=pk)
    return render(request, "record_detail.html", {"record": record})

# Create view
def record_create(request):
    if request.method == "POST":
        form = StudentAttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("record_list")
    else:
        form = StudentAttendanceForm()
    return render(request, "record_form.html", {"form": form})

# Update view
def record_update(request, pk):
    record = get_object_or_404(StudentAttendance, pk=pk)
    if request.method == "POST":
        form = StudentAttendanceForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect("record_list")
    else:
        form = StudentAttendanceForm(instance=record)
    return render(request, "record_form.html", {"form": form})

# Delete view
def record_delete(request, pk):
    record = get_object_or_404(StudentAttendance, pk=pk)
    if request.method == "POST":
        record.delete()
        return redirect("record_list")
    return render(request, "record_confirm_delete.html", {"record": record})