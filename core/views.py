from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Membre
from .serializers import MembreSerializer

class MembreViewSet(viewsets.ModelViewSet):
    """
    Endpoints :
    - GET  /api/membres/     -> Liste tous les membres
    - POST /api/membres/     -> Ajoute un nouveau membre
    """
    queryset = Membre.objects.all()
    serializer_class = MembreSerializer

    # Tu peux personnaliser la réponse après un ajout si besoin
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {"message": "Membre ajouté avec succès !", "data": serializer.data},
            status=status.HTTP_201_CREATED
        )