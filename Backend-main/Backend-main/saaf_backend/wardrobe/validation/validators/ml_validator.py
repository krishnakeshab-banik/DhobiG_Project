from wardrobe.validation.pipeline.base_validator import BaseValidator
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
from torchvision import transforms
from PIL import Image
import torch

class MLClothValidator(BaseValidator):
    def __init__(self, model):
        super().__init__()
        self.model = model
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize([0.485,0.456,0.406],
                                [0.229,0.224,0.225])
        ])
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    def predict(self, image):
        from PIL import Image

        try:
            image.seek(0)

            img = Image.open(image).convert("RGB")
            img = self.transform(img)
            img = img.unsqueeze(0).to(self.device)

            with torch.no_grad():
                output = self.model(img)

                # handle dict output (just in case)
                if isinstance(output, dict):
                    output = list(output.values())[0]

                prob = torch.sigmoid(output).item()

            return prob

        except Exception as e:
            raise Exception(f"Prediction failed: {str(e)}")

    def validate(self, data):
        try:
            print("➡️ Entered ML Validator")

            images = data.get("images")
            print("Images:", images)

            cloth_image = images.get("cloth_image")
            print("Cloth image:", cloth_image)

            if not cloth_image:
                raise Exception("No cloth image")

            print("➡️ Calling predict()")
            prediction = self.predict(cloth_image)

            print("➡️ Prediction done")

            confidence = float(prediction)
            print("ML CONFIDENCE:", confidence)

            # Assuming model outputs high confidence (close to 1.0) for clothing
            # Low confidence (close to 0.0) means non-clothing
            is_cloth = confidence > 0.3  # Lowered threshold for clothing detection

            if is_cloth:
                data["validation"] = {
                    "method": "ml",
                    "confidence": confidence
                }
                return self.run_next(data)

            # If ML says it's not clothing, mark as failed for Gemini fallback
            data["ml_failed"] = True
            print("ML validation failed - not clothing, confidence:", confidence)
            return self.run_next(data)

        except Exception as e:
            print("🔥 ML VALIDATOR ERROR:", str(e))
            # If ML fails, still try Gemini
            data["ml_failed"] = True
            return self.run_next(data)
