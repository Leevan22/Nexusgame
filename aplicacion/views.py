from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from aplicacion.models import Plataforma, Videojuego, Solicitud
from aplicacion.serializers import PlataformaSerializer, VideojuegoSerializer, SolicitudSerializer


# --- PLATAFORMAS ---
@api_view(['GET', 'POST'])
def plataforma_list(request):
    if request.method == 'GET':
        plataformas = Plataforma.objects.all()
        serializer = PlataformaSerializer(plataformas, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = PlataformaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def plataforma_detail(request, pk):
    try:
        plataforma = Plataforma.objects.get(pk=pk)
    except Plataforma.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = PlataformaSerializer(plataforma)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = PlataformaSerializer(plataforma, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        plataforma.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# --- VIDEOJUEGOS (INCLUYE IMAGEN) ---
@api_view(['GET', 'POST'])
def videojuego_list(request):
    if request.method == 'GET':
        videojuegos = Videojuego.objects.all()
        serializer = VideojuegoSerializer(videojuegos, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = VideojuegoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def videojuego_detail(request, pk):
    try:
        videojuego = Videojuego.objects.get(pk=pk)
    except Videojuego.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = VideojuegoSerializer(videojuego)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = VideojuegoSerializer(videojuego, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        videojuego.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# --- SOLICITUDES ---
@api_view(['GET', 'POST'])
def solicitud_list(request):
    if request.method == 'GET':
        solicitudes = Solicitud.objects.all()
        serializer = SolicitudSerializer(solicitudes, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = SolicitudSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def solicitud_detail(request, pk):
    try:
        solicitud = Solicitud.objects.get(pk=pk)
    except Solicitud.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = SolicitudSerializer(solicitud)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = SolicitudSerializer(solicitud, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        solicitud.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)