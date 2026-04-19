import os
from django.conf import settings
from datetime import datetime

class ImageStorageService:

    @staticmethod
    def save_images(user_id, barcode_id, images):
        saved_paths = []
        folder_path = os.path.join(
            settings.MEDIA_ROOT, 
            "cloth_images",
            str(user_id),
            str(barcode_id)
        )
        os.makedirs(folder_path, exist_ok=True)

        for key, image in images.items():

            if not image:
                continue

            # ensure it is a file
            if not hasattr(image, "name"):
                continue

            file_name = f"{datetime.now().timestamp()}_{image.name}"

            file_path = os.path.join(folder_path, file_name)

            with open(file_path, "wb+") as destination:
                for chunk in image.chunks():
                    destination.write(chunk)

            saved_paths.append(file_path)

        return saved_paths