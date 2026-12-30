from rest_framework import serializers

from .models import Post


class PostSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    tags = serializers.SlugRelatedField(many=True, read_only=True, slug_field="name")

    class Meta:
        model = Post
        fields = ["id", "title", "body", "author", "tags", "is_published", "created_at"]
        read_only_fields = ["id", "author", "created_at"]
