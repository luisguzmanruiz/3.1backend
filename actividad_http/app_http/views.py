from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json

# simulación de base de datos
tareas_db = [
    {"id": 1, "titulo": "Estudiar Django"},
    {"id": 2, "titulo": "Hacer tarea HTTP"}
]

@csrf_exempt
def tareas(request):

    # GET
    if request.method == "GET":
        return JsonResponse({"tareas": tareas_db}, status=200)

    try:
        data = json.loads(request.body) if request.body else {}
    except:
        return JsonResponse({"error": "JSON inválido"}, status=400)

    # POST
    if request.method == "POST":

        titulo = data.get("titulo")

        if not titulo:
            return JsonResponse({"error": "falta el titulo"}, status=400)

        nueva_tarea = {
            "id": len(tareas_db) + 1,
            "titulo": titulo
        }

        tareas_db.append(nueva_tarea)

        return JsonResponse({
            "mensaje": "tarea creada",
            "tarea": nueva_tarea
        }, status=201)

    # PUT
    elif request.method == "PUT":

        if "id" not in data:
            return JsonResponse({"error": "falta id"}, status=400)

        id_tarea = int(data["id"])

        for tarea in tareas_db:
            if tarea["id"] == id_tarea:

                tarea["titulo"] = data.get("titulo", tarea["titulo"])

                return JsonResponse({
                    "mensaje": "tarea actualizada",
                    "tarea": tarea
                }, status=200)

        return JsonResponse({"error": "tarea no encontrada"}, status=404)

    # DELETE
    elif request.method == "DELETE":

        if "id" not in data:
            return JsonResponse({"error": "falta id"}, status=400)

        id_tarea = int(data["id"])

        for tarea in tareas_db:
            if tarea["id"] == id_tarea:

                tareas_db.remove(tarea)

                return JsonResponse({"mensaje": "tarea eliminada"}, status=200)

        return JsonResponse({"error": "tarea no encontrada"}, status=404)

    return JsonResponse({"error": "metodo no permitido"}, status=405)