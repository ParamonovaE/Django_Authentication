from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.permissions import RequirePermission

MOCK_PRODUCTS = [
    {"id": 1, "name": "Молоко"},
    {"id": 2, "name": "Хлеб"},
    {"id": 3, "name": "Сыр"},
]


class ProductsListView(APIView):
    permission_classes = [RequirePermission("products", "read")]
    def get(self, request):
        return Response(MOCK_PRODUCTS)


class ProductsCreateView(APIView):
    permission_classes = [RequirePermission("products", "write")]
    def post(self, request):
        product = request.data
        product["id"] = len(MOCK_PRODUCTS) + 1
        MOCK_PRODUCTS.append(product)
        return Response(
            {"message": "Товар создан", "product": product}
        )
