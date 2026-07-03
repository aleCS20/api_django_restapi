from django_filters import rest_framework as filters
from core import models

class BaseFilter(filters.FilterSet):
    id = filters.NumberFilter(field_name="id", lookup_expr="exact")
    is_active = filters.BooleanFilter(field_name="is_active", lookup_expr="icontains")
    
    class Meta:
        abstract = True

class TeamGroupFilter(BaseFilter):
    name = filters.CharFilter(field_name="name", lookup_expr="icontains")
    
    class Meta:
        models = models.TeamGroup
        fields = ['name']

class PlayerFilter(BaseFilter):
    name = filters.CharFilter(field_name="name", lookup_expr="icontains")
    foot_size = filters.NumberFilter(field_name="foot_size", lookup_expr="gte")
    height = filters.NumberFilter(field_name="height", lookup_expr="lt")

    class Meta:
        models = models.Person
        fields = ["name"]

