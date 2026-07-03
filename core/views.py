from rest_framework import viewsets
from core import models, serializers, filters
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny, IsAuthenticated

class BaseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend]

class TeamGroupViewSet(BaseViewSet):
    queryset = models.TeamGroup.objects.all()
    serializer_class = serializers.TeamGroupSerializer
    filterset_class = filters.TeamGroupFilter

class TeamViewSet(BaseViewSet):
    queryset = models.Team.objects.all()
    serializer_class = serializers.TeamSerializer

class PlayerViewSet(BaseViewSet):
    queryset = models.Player.objects.all()
    serializer_class = serializers.PlayerSerializer
    filterset_class = filters.PlayerFilter

    @action(detail=False, methods=["get"], url_path="canhotos")
    def canhotos(self, request):
        players = self.get_queryset().filter(
            foot_preference=models.Player.FootPreference.LEFT
        )
        serializer = self.get_serializer(players, many=True)
        return self.response(serializer.data)

class CoachViewSet(BaseViewSet):
    queryset = models.Coach.objects.all()
    serializer_class = serializers.CoachSerializer

