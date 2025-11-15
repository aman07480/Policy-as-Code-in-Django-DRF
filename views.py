from rest_framework.views import APIView
from rest_framework.response import Response
from .permissions import DynamicPolicyPermission

class OrderView(APIView):
    permission_classes = [DynamicPolicyPermission]

    def get(self, request):
        return Response({"msg": "Orders List"})

    def post(self, request):
        return Response({"msg": "Order Created"})
