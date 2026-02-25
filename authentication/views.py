from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

class CustomLoginView(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data,
                                           context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)

        # On prépare la réponse
        response = Response({
            'message': 'Connexion réussie',
            'user_id': user.pk,
            'username': user.username
        })

        # On ajoute le cookie à la réponse
        response.set_cookie(
            key='auth_token',
            value=token.key,
            httponly=True,  # Empêche l'accès via JavaScript (protection XSS)
            samesite='Lax',  # Protection CSRF
            secure=False,   # Mettre à True en production (HTTPS)
        )
        
        return response

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # On supprime le token côté serveur
        request.user.auth_token.delete()
        
        # On crée la réponse et on efface le cookie côté client
        response = Response({"message": "Déconnexion réussie"})
        response.delete_cookie('auth_token')
        return response