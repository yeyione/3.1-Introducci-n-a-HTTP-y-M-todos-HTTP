from django.shortcuts import render


from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import json


tareas = [
    {'id': 1, 'titulo': 'Aprender Django', 'completada': False},
    {'id': 2, 'titulo': 'Practicar HTTP', 'completada': False},
]
contador_id = 3

@csrf_exempt  
def manejar_tareas(request):
    global contador_id, tareas
    
    
    if request.method == 'GET':
        return JsonResponse({'tareas': tareas, 'total': len(tareas)}, status=200)
    
    
    elif request.method == 'POST':
        try:
            
            data = json.loads(request.body)
            
            
            if not data.get('titulo'):
                return JsonResponse({'error': 'El título es obligatorio'}, status=400)
            
            
            nueva_tarea = {
                'id': contador_id,
                'titulo': data['titulo'],
                'completada': data.get('completada', False)
            }
            
            tareas.append(nueva_tarea)
            contador_id += 1
            
            return JsonResponse({
                'mensaje': 'Tarea creada exitosamente',
                'tarea': nueva_tarea
            }, status=201)  
            
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Formato JSON inválido'}, status=400)
    
    else:
        return HttpResponse('Método no permitido', status=405)

@csrf_exempt
def manejar_tarea(request, tarea_id):
    global tareas
    
    
    tarea_encontrada = None
    for tarea in tareas:
        if tarea['id'] == tarea_id:
            tarea_encontrada = tarea
            break
    
    
    if tarea_encontrada is None:
        return JsonResponse({'error': 'Tarea no encontrada'}, status=404)
    
    
    if request.method == 'GET':
        return JsonResponse({'tarea': tarea_encontrada}, status=200)
    

    elif request.method == 'PUT':
        try:
            data = json.loads(request.body)
            
            
            tarea_encontrada['titulo'] = data.get('titulo', tarea_encontrada['titulo'])
            tarea_encontrada['completada'] = data.get('completada', tarea_encontrada['completada'])
            
            return JsonResponse({
                'mensaje': 'Tarea actualizada exitosamente',
                'tarea': tarea_encontrada
            }, status=200)
            
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Formato JSON inválido'}, status=400)
    
    
    elif request.method == 'DELETE':
        
        tareas = [t for t in tareas if t['id'] != tarea_id]
        return HttpResponse('Tarea eliminada exitosamente', status=200)
    
    
    else:
        return HttpResponse('Método no permitido', status=405)
    
def inicio(request):
    return JsonResponse({
        'mensaje': 'Bienvenido a la API de Tareas',
        'descripcion': 'Sistema de simulación HTTP con Django',
        'endpoints_disponibles': {
            'GET /api/tareas/': 'Obtener todas las tareas',
            'POST /api/tareas/': 'Crear una nueva tarea',
            'GET /api/tareas/{id}/': 'Obtener una tarea específica',
            'PUT /api/tareas/{id}/': 'Actualizar una tarea',
            'DELETE /api/tareas/{id}/': 'Eliminar una tarea'
        },
        'ejemplos': {
            'listar_todas': 'http://localhost:8000/api/tareas/',
            'crear_tarea': 'POST a http://localhost:8000/api/tareas/ con JSON {"titulo": "Nueva tarea"}',
            'ver_tarea_1': 'http://localhost:8000/api/tareas/1/'
        },
        'estado': 'API funcionando correctamente',
        'nota': 'Usa Thunder Client o Postman para probar los métodos POST, PUT y DELETE'
    }, status=200, json_dumps_params={'indent': 2})