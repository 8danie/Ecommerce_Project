from rest_framework import serializers
from gestion.apps.Ecommerce.models import Category, Product


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ['id', 'name', 'date_added', 'is_active']

    def validate_name(self, value):
        if Category.objects.filter(name=value).exists():
            raise serializers.ValidationError('Category already exists')
        return value


class ProductListSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = ['id', 'title', 'price', 'date_added', 'description',
                  'category', 'ecoscore']

    def validate_title(self, value):
        if Product.objects.filter(title=value).exists():
            raise serializers.ValidationError('Product already exists')
        return value

    def validate(self, data):
        if data['title'] not in data['description']:
            raise serializers.ValidationError('Title must be in description')
        return data


class ProductDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = ['id', 'title', 'price', 'description', 'category',
                  'date_added']
