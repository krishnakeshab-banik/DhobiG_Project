## --------------------------- Code Below Added in Second Iteration ---------------------------
import cv2
import numpy as np

class BarcodeScanner:

    @staticmethod
    def scan_barcode(image_file):
        try:
            from pyzbar.pyzbar import decode
        except ImportError:
            return None

        file_bytes = np.asarray(bytearray(image_file.read()), dtype=np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

        barcodes = decode(image)
        if not barcodes:
            return None
        
        barcode_data = barcodes[0].data.decode("utf-8")
        print(barcode_data)
        return barcode_data