from django.shortcuts import render

# Create your views here.
import json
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
            return JsonResponse({
                'success': False,
                'message': 'All fields are required.'
            }, status=400)

        enquiry = Enquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )

        return JsonResponse({
            'success': True,
            'message': 'Enquiry submitted successfully!',
            'id': enquiry.id
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'message': 'Invalid JSON data.'
        }, status=400)
