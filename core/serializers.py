from rest_framework import serializers
from .models import Membre

class MembreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Membre
        fields = '__all__' # Expose tous les champs de ton modèle