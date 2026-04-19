from django.urls import path
from wardrobe.api.views.barcode_views import *

urlpatterns = [
    path("validate/", BarcodeValidationView.as_view(), name="validate-barcode"),
    path("scan/", BarcodeScanView.as_view(), name="scan-barcode"),
]