from rest_framework import serializers

from gestion.apps.Ecommerce.models import Category, Departement, Product


class DepartementSerializer(serializers.ModelSerializer):

    class Meta:
        model = Departement
        fields = ["id", "name", "description", "responsable", "date_added", "is_active"]

    def validate_name(self, value):
        if Departement.objects.filter(name=value).exists():
            raise serializers.ValidationError("Departement already exists")
        return value


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ["id", "name", "description", "departement", "date_added", "is_active"]

    def validate_name(self, value):
        if Category.objects.filter(name=value).exists():
            raise serializers.ValidationError("Category already exists")
        return value


class ProductListSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "price",
            "date_added",
            "description",
            "category",
            "ecoscore",
        ]

    def validate_name(self, value):
        if Product.objects.filter(name=value).exists():
            raise serializers.ValidationError("Product already exists")
        return value

    def validate(self, data):
        if data["name"] not in data["description"]:
            raise serializers.ValidationError("name must be in description")
        return data


class ProductDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = ["id", "title", "price", "description", "category", "date_added"]
