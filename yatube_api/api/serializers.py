"""Сериализаторы API Yatube."""
from django.contrib.auth import get_user_model
from rest_framework import serializers

from posts.models import Comment, Follow, Group, Post

User = get_user_model()


class PostSerializer(serializers.ModelSerializer):
    """Преобразование публикации."""

    author = serializers.SlugRelatedField(
        read_only=True, slug_field='username',
    )

    class Meta:
        """Поля публикации."""

        model = Post
        fields = '__all__'


class GroupSerializer(serializers.ModelSerializer):
    """Преобразование сообщества."""

    class Meta:
        """Поля сообщества."""

        model = Group
        fields = '__all__'


class CommentSerializer(serializers.ModelSerializer):
    """Преобразование комментария."""

    author = serializers.SlugRelatedField(
        read_only=True, slug_field='username',
    )

    class Meta:
        """Поля комментария."""

        model = Comment
        fields = '__all__'
        read_only_fields = ('post',)


class FollowSerializer(serializers.ModelSerializer):
    """Преобразование и проверка подписки."""

    user = serializers.SlugRelatedField(read_only=True, slug_field='username')
    following = serializers.SlugRelatedField(
        queryset=User.objects.all(), slug_field='username',
    )

    class Meta:
        """Поля подписки."""

        model = Follow
        fields = ('user', 'following')

    def validate_following(self, following):
        """Запретить подписку на себя и повторную подписку."""
        user = self.context['request'].user
        if user == following:
            raise serializers.ValidationError('Нельзя подписаться на себя.')
        if Follow.objects.filter(user=user, following=following).exists():
            raise serializers.ValidationError(
                'Вы уже подписаны на пользователя.',
            )
        return following
