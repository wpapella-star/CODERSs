from django.shortcuts import render
from django.http import JsonResponse
from .models import Certificate

def verify_certificate(request):
    cert_no = request.GET.get('certificate')

    if not cert_no:
        return JsonResponse({"error": "Certificate number required"}, status=400)

    cert_no = cert_no.strip()   # input sanitization

    try:
        cert = Certificate.objects.get(certificate_number=cert_no)
        return JsonResponse({
            "status": "valid",
            "name": cert.full_name,
            "course": cert.course,
            "issued": cert.issued_date
        })
    except Certificate.DoesNotExist:
        return JsonResponse({"status": "invalid"}, status=404)
