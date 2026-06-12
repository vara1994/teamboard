from rest_framework import serializers

from .models import KBEntry


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True)
    company_name = serializers.CharField(max_length=255)
    email = serializers.EmailField()


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True)


class KBQuerySerializer(serializers.Serializer):
    search = serializers.CharField(max_length=255)

    def validate_search(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Search term cannot be blank.")
        return value.strip()


class KBEntrySerializer(serializers.ModelSerializer):
    id = serializers.CharField(source="pk", read_only=True)

    class Meta:
        model = KBEntry
        fields = ["id", "question", "answer", "category"]
