import json
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
# from wardrobe.services.basket_service import BasketService
# from wardrobe.services.barcode_service import SuperBarcodeService
# from wardrobe.services.cloth_service import SuperClothService
from wardrobe.services.enhanced.barcode_enhanced import SuperBarcodeService
from wardrobe.services.enhanced.cloth_enhanced import SuperClothService
## ----------------------- Code Below Added in First Iteration ---------------------------------
class BarcodeValidationView(APIView):

    def post(self, request):

        barcode_id = request.data.get("barcode_id")

        if not barcode_id:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": "VALIDATION_ERROR",
                        "message": "barcode_id is required"
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        exists = SuperClothService.validate_barcode(barcode_id)

        return Response(
            {
                "success": True,
                "data": {
                    "exists": exists
                }
            },
            status=status.HTTP_200_OK
        )

## -------------------- Code Below Added in Second Iteration ----------------------------- 

## Barcode Scan API
class BarcodeScanView(APIView):

    def post(self, request):

        image = request.FILES.get("barcode_image")

        if not image:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": "VALIDATION_ERROR",
                        "message": "barcode_image is required"
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            service = SuperBarcodeService()
            result = service.scan_barcode_image(image)

            return Response(
                {
                    "success": True,
                    "data": result
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:

            return Response(
                {
                    "success": False,
                    "error": {
                        "code": e.__class__.__name__,
                        "message": str(e)
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )
    
