from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from .models import Complaint
from django.db.models import Count

def report_view(request):
    if request.method == "POST":
        image = request.FILES.get("image")
        description = request.POST.get("description", "").strip()
        category = request.POST.get("category")
        latitude = request.POST.get("latitude")
        longitude = request.POST.get("longitude")

        if not all([image, description, category, latitude, longitude]):
            messages.error(request, "Tum alanlari doldurun ve konum izni verin.")
            return redirect("report")

        try:
            latitude = float(latitude)
            longitude = float(longitude)
        except ValueError:
            messages.error(request, "Gecersiz konum bilgisi.")
            return redirect("report")

        Complaint.objects.create(
            image=image,
            description=description,
            category=category,
            latitude=latitude,
            longitude=longitude,
        )
        messages.success(request, "Sikayetiniz basariyla kaydedildi.")
        return redirect("report")

    categories = Complaint.CATEGORY_CHOICES
    return render(request, "report.html", {"categories": categories})

def map_view(request):
    complaints = Complaint.objects.all().order_by("-created_at")
    marker_data = [
        {
            "lat": complaint.latitude,
            "lng": complaint.longitude,
            "category": complaint.category,
            "categoryLabel": complaint.get_category_display(),
            "description": complaint.description,
            "image": complaint.image.url,
            "status": complaint.get_status_display(),
        }
        for complaint in complaints
    ]
    context = {
        "complaints": complaints,
        "marker_data": marker_data,
    }
    return render(request, "map.html", context)


@login_required(login_url="login")
@user_passes_test(lambda user: user.is_staff, login_url="map")
def admin_map_view(request):
    if request.method == "POST":
        complaint_id = request.POST.get("complaint_id")
        action = request.POST.get("action", "update")
        status = request.POST.get("status")
        valid_statuses = {choice[0] for choice in Complaint.STATUS_CHOICES}

        if not complaint_id:
            messages.error(request, "Gecersiz islem.")
        else:
            complaint = get_object_or_404(Complaint, id=complaint_id)

            if action == "delete":
                complaint.delete()
                messages.success(request, "Sikayet silindi.")
            elif action == "update" and status in valid_statuses:
                complaint.status = status
                complaint.save(update_fields=["status"])
                messages.success(request, "Sikayet durumu guncellendi.")
            else:
                messages.error(request, "Gecersiz islem.")

        return redirect("admin_map")

    complaints = Complaint.objects.all().order_by("-created_at")
    marker_data = [
        {
            "lat": complaint.latitude,
            "lng": complaint.longitude,
            "category": complaint.category,
            "categoryLabel": complaint.get_category_display(),
            "description": complaint.description,
            "image": complaint.image.url,
            "status": complaint.get_status_display(),
        }
        for complaint in complaints
    ]
    context = {
        "complaints": complaints,
        "marker_data": marker_data,
        "statuses": Complaint.STATUS_CHOICES,
    }
    return render(request, "admin_map.html", context)

@login_required(login_url="login")
@user_passes_test(lambda user: user.is_staff, login_url="map")
def admin_dashboard_view(request):
    selected_category = request.GET.get("category", "all")
    selected_status = request.GET.get("status", "all")
    search_query = request.GET.get("q", "").strip()

    complaints = Complaint.objects.all().order_by("-created_at")

    if selected_category != "all":
        complaints = complaints.filter(category=selected_category)

    if selected_status != "all":
        complaints = complaints.filter(status=selected_status)

    if search_query:
        complaints = complaints.filter(description__icontains=search_query)

    total_count = Complaint.objects.count()
    pending_count = Complaint.objects.filter(status="pending").count()
    solved_count = Complaint.objects.filter(status="solved").count()
    filtered_count = complaints.count()

    category_stats_qs = complaints.values("category").annotate(total=Count("id"))
    status_stats_qs = complaints.values("status").annotate(total=Count("id"))

    category_label_map = dict(Complaint.CATEGORY_CHOICES)
    status_label_map = dict(Complaint.STATUS_CHOICES)

    category_stats = [
        {
            "label": category_label_map.get(item["category"], item["category"]),
            "total": item["total"],
        }
        for item in category_stats_qs
    ]
    status_stats = [
        {
            "label": status_label_map.get(item["status"], item["status"]),
            "total": item["total"],
        }
        for item in status_stats_qs
    ]

    context = {
        "complaints": complaints[:80],
        "category_choices": Complaint.CATEGORY_CHOICES,
        "status_choices": Complaint.STATUS_CHOICES,
        "selected_category": selected_category,
        "selected_status": selected_status,
        "search_query": search_query,
        "total_count": total_count,
        "pending_count": pending_count,
        "solved_count": solved_count,
        "filtered_count": filtered_count,
        "category_stats": category_stats,
        "status_stats": status_stats,
    }
    return render(request, "admin_dashboard.html", context)