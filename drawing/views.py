import base64, json
from django.core.files.base import ContentFile
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Drawing

def index(request):
    return render(request, "drawing/index.html")

@csrf_exempt
def save_drawing(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body.decode("utf-8"))
            image_data = data["image"].split(",")[1]  # strip "data:image/png;base64,"
            image_file = ContentFile(base64.b64decode(image_data), "drawing.png")

            user = request.user if request.user.is_authenticated else None
            drawing = Drawing.objects.create(user=user, image=image_file)

            return JsonResponse({"status": "success", "id": drawing.id})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=500)

    return JsonResponse({"status": "error", "message": "Invalid request"}, status=400)
