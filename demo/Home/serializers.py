from rest_framework import serializers


# Serializers define the API representation.
class PostSerializer(serializers.Serializer):
    print("in seriealizer")
