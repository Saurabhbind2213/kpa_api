from rest_framework import viewsets
from .models import KPAForm
from .serializers import KPAFormSerializer

class KPAFormViewSet(viewsets.ModelViewSet):
    queryset = KPAForm.objects.all()
    serializer_class = KPAFormSerializer
