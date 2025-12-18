#from django.shortcuts import render

# Create your views here.
'''from django.shortcuts import render, get_object_or_404, redirect
from .models import WasteBin
from .forms import WasteBinForm, UpdateFillForm

def dashboard(request):
    bins = WasteBin.objects.all().order_by('bin_id')
    # counts for summary
    empty = bins.filter(fill_level__lt=50).count()
    half = bins.filter(fill_level__gte=50, fill_level__lt=80).count()
    full = bins.filter(fill_level__gte=80).count()
    labels = [b.bin_id for b in bins]
    data = [b.fill_level for b in bins]

    context = {
        'bins': bins,
        'counts': {'Empty': empty, 'Half': half, 'Full': full},
        'labels': labels,
        'data': data,
    }
    return render(request, 'wasteapp/dashboard.html', context)

def add_bin(request):
    if request.method == 'POST':
        form = WasteBinForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = WasteBinForm()
    return render(request, 'wasteapp/add_bin.html', {'form': form})

def update_fill(request, pk):
    bin_obj = get_object_or_404(WasteBin, pk=pk)
    if request.method == 'POST':
        form = UpdateFillForm(request.POST, instance=bin_obj)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = UpdateFillForm(instance=bin_obj)
    return render(request, 'wasteapp/update_fill.html', {'form': form, 'bin': bin_obj})'''


'''from django.shortcuts import render, redirect, get_object_or_404
from .models import Bin, History
from django.utils import timezone
import random

def dashboard(request):
    bins = Bin.objects.all()
    for b in bins:
        History.objects.create(bin=b, fill_level=b.fill_level)

    labels = [b.bin_id for b in bins]
    data = [b.fill_level for b in bins]

    counts = {"Empty": 0, "Half": 0, "Full": 0}
    for b in bins:
        if b.fill_level >= 80:
            counts["Full"] += 1
        elif b.fill_level >= 50:
            counts["Half"] += 1
        else:
            counts["Empty"] += 1

    return render(request, "wasteapp/dashboard.html", {
        "bins": bins, "labels": labels, "data": data, "counts": counts
    })

def update_fill(request, pk):
    bin = get_object_or_404(Bin, pk=pk)
    if request.method == "POST":
        new_fill = int(request.POST.get("fill_level"))
        bin.fill_level = new_fill
        bin.last_updated = timezone.now()
        bin.save()

        # Simulated Alert
        if new_fill >= 80:
            print(f"⚠ ALERT: Bin {bin.bin_id} is nearly full at {new_fill}%!")

        return redirect("dashboard")

    return render(request, "wasteapp/update_fill.html", {"bin": bin})'''

'''from django.shortcuts import render, get_object_or_404, redirect
from .models import Bin, BinHistory, WasteReport
from django.http import HttpResponse
import csv

def dashboard(request):
    bins = Bin.objects.all()
    
    # Counts for summary
    counts = {
        'Empty': bins.filter(fill_level__lt=50).count(),
        'Half': bins.filter(fill_level__gte=50, fill_level__lt=80).count(),
        'Full': bins.filter(fill_level__gte=80).count()
    }

    # Labels and data for chart
    labels = [b.bin_id for b in bins]
    data = [b.fill_level for b in bins]

    # Top 3 full bins
    top_full_bins = bins.order_by('-fill_level')[:3]

    context = {
        'bins': bins,
        'counts': counts,
        'labels': labels,
        'data': data,
        'top_full_bins': top_full_bins
    }
    return render(request,'wasteapp/dashboard.html',context)

def update_fill(request, pk):
    bin = get_object_or_404(Bin, pk=pk)
    if request.method=='POST':
        fill_level = int(request.POST.get('fill_level'))
        bin.fill_level = fill_level
        bin.save()
        BinHistory.objects.create(bin=bin, fill_level=fill_level)
        return redirect('dashboard')
    return render(request,'wasteapp/update_fill.html',{'bin':bin})

def upload_report(request):
    if request.method == 'POST':
        location = request.POST.get('location')
        image = request.FILES['image']
        WasteReport.objects.create(location=location,image=image)
        return redirect('dashboard')
    return render(request,'wasteapp/upload_report.html')

def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="bins.csv"'

    writer = csv.writer(response)
    writer.writerow(['Bin ID', 'Location', 'Fill Level', 'Waste Type'])

    bins = Bin.objects.all()
    for bin in bins:
        writer.writerow([bin.bin_id, bin.location, bin.fill_level, bin.waste_type])

    return response'''

from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.utils import timezone
import csv

from .models import Bin, BinHistory, WasteReport

def dashboard(request):
    bins = Bin.objects.all()
    reports = WasteReport.objects.all().order_by('-date')[:24]  # latest reports

    # Update scores (light-weight; in real app do via cron/task)
    for b in bins:
        b.update_score()

    # prepare chart data
    labels = [b.bin_id for b in bins]
    data = [b.fill_level for b in bins]

    counts = {
        'Empty': bins.filter(fill_level__lt=50).count(),
        'Half': bins.filter(fill_level__gte=50, fill_level__lt=80).count(),
        'Full': bins.filter(fill_level__gte=80).count(),
    }

    # top full bins
    top_full_bins = bins.order_by('-fill_level')[:3]

    return render(request, 'wasteapp/dashboard.html', {
        'bins': bins,
        'reports': reports,
        'labels': labels,
        'data': data,
        'counts': counts,
        'top_full_bins': top_full_bins,
    })


def update_fill(request, pk):
    bin = get_object_or_404(Bin, pk=pk)
    if request.method == 'POST':
        fill = request.POST.get('fill_level')
        if fill is not None and fill.isdigit():
            bin.fill_level = int(fill)
            bin.last_cleaned = timezone.now()
            bin.save()
            # create history snapshot
            BinHistory.objects.create(bin=bin, fill_level=bin.fill_level, score=bin.score)
        return redirect('dashboard')
    return render(request, 'wasteapp/update_fill.html', {'bin': bin})


def upload_report(request):
    if request.method == 'POST':
        location = request.POST.get('location', '')
        waste_type = request.POST.get('waste_type', '')
        image = request.FILES.get('image')
        if image:
            WasteReport.objects.create(location=location, waste_type=waste_type, image=image)
            return redirect('dashboard')
    return render(request, 'wasteapp/upload_report.html')

def generate_report(request):
    # Create the HttpResponse object with CSV header
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="waste_reports.csv"'

    writer = csv.writer(response)
    # Header row
    writer.writerow(['Location', 'Waste Type', 'Date', 'Resolved'])

    # Get all waste reports
    reports = WasteReport.objects.all()
    for r in reports:
        writer.writerow([r.location, r.waste_type, r.date.strftime("%Y-%m-%d %H:%M"), r.resolved])

    return response

def export_csv(request):
    # export current bin data
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="bins.csv"'
    writer = csv.writer(response)
    writer.writerow(['Bin ID', 'Location', 'Waste Type', 'Fill Level', 'Predicted Days', 'Score'])
    for b in Bin.objects.all():
        writer.writerow([b.bin_id, b.location, b.waste_type, b.fill_level, b.predict_fill_days, b.score])
    return response

# views.py

from django.db.models import Count, Q

def dashboard(request):
    bins = Bin.objects.all().prefetch_related('history')
    reports = WasteReport.objects.all().order_by('-date')[:8]

    # Categorize bins by cleanliness (based on score)
    good_bins = bins.filter(score__gte=5).count()
    avg_bins = bins.filter(score__lt=5, score__gte=0).count()
    poor_bins = bins.filter(score__lt=0).count()

    # Cleanliness alert
    low_score_bins = bins.filter(score__lt=0)

    # Chart data
    labels = [b.bin_id for b in bins]
    data = [b.fill_level for b in bins]

    counts = {
        "Empty": bins.filter(fill_level__lt=50).count(),
        "Half": bins.filter(fill_level__gte=50, fill_level__lt=80).count(),
        "Full": bins.filter(fill_level__gte=80).count(),
    }

    context = {
        "bins": bins,
        "reports": reports,
        "counts": counts,
        "labels": labels,
        "data": data,
        "good_bins": good_bins,
        "avg_bins": avg_bins,
        "poor_bins": poor_bins,
        "low_score_bins": low_score_bins,
    }

    return render(request, "wasteapp/dashboard.html", context)



