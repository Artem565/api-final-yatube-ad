"""Представления API публикаций, групп, комментариев и подписок."""
from django.shortcuts import get_object_or_404
from rest_framework import filters, mixins, viewsets
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import (
    IsAuthenticated, IsAuthenticatedOrReadOnly,
)

from posts.models import Follow, Group, Post

from .permissions import IsAuthorOrReadOnly
from .serializers import (
    CommentSerializer, FollowSerializer, GroupSerializer, PostSerializer,
)


class OptionalLimitOffsetPagination(LimitOffsetPagination):
    """Включить пагинацию, когда указаны параметры limit или offset."""

    default_limit = 10

    def paginate_queryset(self, queryset, request, view=None):
        """Вернуть список без обёртки, если параметры пагинации не заданы."""
        params = request.query_params
        if 'limit' not in params and 'offset' not in params:
            return None
        return super().paginate_queryset(queryset, request, view)


class PostViewSet(viewsets.ModelViewSet):
    """Чтение и редактирование публикаций."""

    queryset = Post.objects.select_related('author', 'group').order_by('id')
    serializer_class = PostSerializer
    permission_classes = (IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly)
    pagination_class = OptionalLimitOffsetPagination

    def perform_create(self, serializer):
        """Назначить автором текущего пользователя."""
        serializer.save(author=self.request.user)


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """Получение списка и данных сообществ."""

    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)


class CommentViewSet(viewsets.ModelViewSet):
    """Комментарии к выбранной публикации."""

    serializer_class = CommentSerializer
    permission_classes = (IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly)

    def get_post(self):
        """Получить публикацию из URL или вернуть 404."""
        return get_object_or_404(Post, pk=self.kwargs['post_id'])

    def get_queryset(self):
        """Получить комментарии только указанной публикации."""
        return self.get_post().comments.select_related('author').all()

    def perform_create(self, serializer):
        """Сохранить автора и публикацию комментария."""
        serializer.save(author=self.request.user, post=self.get_post())


class FollowViewSet(mixins.CreateModelMixin, mixins.ListModelMixin,
                    viewsets.GenericViewSet):
    """Просмотр и создание подписок текущего пользователя."""

    serializer_class = FollowSerializer
    permission_classes = (IsAuthenticated,)
    filter_backends = (filters.SearchFilter,)
    search_fields = ('following__username',)

    def get_queryset(self):
        """Ограничить список подписками текущего пользователя."""
        return Follow.objects.filter(user=self.request.user).select_related(
            'user', 'following',
        )

    def perform_create(self, serializer):
        """Назначить подписчиком текущего пользователя."""
        serializer.save(user=self.request.user)
