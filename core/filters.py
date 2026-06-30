from django_filters import rest_framework as filters
from .models import TeamGroup

class FiltersRumoAoHexa(filters.Filter):
    group_team = filters.CharFilter(field_name="name", lookup_expr="Grupo B")

    class Meta:
        model = TeamGroup
        fields = ['name', 'team_name']
