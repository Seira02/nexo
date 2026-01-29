import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

# In-memory storage (resets when server restarts)
LIVE_METRICS = {}

def dashboard(request):
    return render(request, "dashboard.html")

@csrf_exempt
def live_api(request):
    global LIVE_METRICS

    if request.method == "POST":
        LIVE_METRICS = json.loads(request.body.decode())
        return JsonResponse({"status": "ok"})

    return JsonResponse(LIVE_METRICS)
