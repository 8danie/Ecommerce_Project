from django.urls import reverse_lazy, reverse
from rest_framework import APITestCase
from gestion.apps.Ecommerce.models import Category, Product
from gestion.apps.Ecommerce.mocks import mock_openfoodfact_success, ECOSCORE_GRADE
from unittest import mock


class TestCategory(APITestCase):
    url = reverse_lazy('category_list')

    def format_datetime(self, value):
        return value.strftime("%Y-%m-%dT%H:%M:%S.%fZ")

    def test_list(self):
        category = Category.objects.create(name='Patisserie', active=False)
        Category.objects.create(name='Artisanat', active=True)

        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        excepted = [
            {
                'id': category.pk,
                'name': category.name,
                'date_added': self.format_datetime(category.date_added)
            }
        ]
        self.assertEqual(excepted, response.json())

    def test_create(self):
        self.assertFalse(Category.objects.exists())
        response = self.client.post(
            self.url, data={'name': 'Nouvelle catégorie'})

        self.assertEqual(response.status_code, 405)
        self.assertFalse(Category.objects.exists())

    def test_detail(self):
        url_detail = reverse('category-detail',
                             kwargs={'pk': self.category.pk})
        response = self.client.get(url_detail)
        self.assertEqual(response.status_code, 200)
        excepted = {
            'id': self.category.pk,
            'name': self.category.name,
            'date_added': self.format_datetime(self.category.date_added),
        }
        self.assertEqual(excepted, response.json())

    def get_product_detail_data(self, product):
        return {
            'id': Product.pk,
            'title': Product.title,
            'date_added': self.format_datetime(product.date_added),
            'category': Product.category_id,
            'ecoscore': ECOSCORE_GRADE
        }


class TestProduct(TestCategory):
    @mock.patch('Ecommerce.models.Product.call_external_api',
                mock_openfoodfact_success)
    def test_detail(self):
        response = self.client.get(reverse('product-detail',
                                           kwargs={'pk': self.product.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.get_product_detail_data(self.product),
                         response.json())
