from django.shortcuts import render

import json
import os
import secrets
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .models import Enquiry


@csrf_exempt
@require_POST
def submit_enquiry(request):
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        phone = data.get('phone', '').strip()
        message = data.get('message', '').strip()

        if not all([name, email, phone, message]):
            return JsonResponse({'success': False, 'message': 'All fields are required.'}, status=400)

        enquiry = Enquiry.objects.create(
            name=name, email=email, phone=phone, message=message
        )
        return JsonResponse({
            'success': True,
            'message': 'Enquiry submitted successfully!',
            'id': enquiry.id
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'message': 'Invalid JSON data.'}, status=400)


@csrf_exempt
@require_POST
def temporary_create_admin(request):
    setup_token = os.environ.get("ADMIN_SETUP_TOKEN")
    supplied_token = request.headers.get("X-Setup-Token", "")

    if not setup_token or not secrets.compare_digest(supplied_token, setup_token):
        return JsonResponse({"success": False, "message": "Not authorized."}, status=403)

    User = get_user_model()
    if User.objects.filter(is_superuser=True).exists():
        return JsonResponse({"success": False, "message": "An admin account already exists."}, status=409)

    try:
        data = json.loads(request.body)
        username = data.get("username", "").strip()
        email = data.get("email", "").strip()
        password = data.get("password", "")

        if not username or not email or len(password) < 12:
            return JsonResponse({
                "success": False,
                "message": "Enter username and email, and use a password of at least 12 characters."
            }, status=400)

        if User.objects.filter(username=username).exists():
            return JsonResponse({"success": False, "message": "That username is already taken."}, status=400)

        User.objects.create_superuser(username=username, email=email, password=password)
        return JsonResponse({"success": True, "message": "Admin account created. Remove ADMIN_SETUP_TOKEN from Render now."}, status=201)

    except (json.JSONDecodeError, TypeError, ValueError):
        return JsonResponse({"success": False, "message": "Invalid account details."}, status=400)
