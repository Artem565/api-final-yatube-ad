"""Права доступа к объектам API."""
from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAuthorOrReadOnly(BasePermission):
    """Чтение доступно всем, изменение — автору."""

    def has_object_permission(self, request, view, obj):
        """Проверить метод запроса и автора объекта."""
        return request.method in SAFE_METHODS or obj.author == request.user
