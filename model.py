from inference import get_model
import supervision as sv
import cv2
import os

# Set API key (optional if already set in environment variables)
os.environ["ROBOFLOW_API_KEY"] = "QVrTd4LXRB7gDLypfCy0"

# Define the image file path
image_file = "C:/Users/hp/Downloads/1000_F_614917913_jKt67gV6ZKuoDfGvDYxiE9IVdiYRVHOS-removebg-preview.jpg"

# Load the image (ensure the file exists in the working directory)
image = cv2.imread(image_file)
if image is None:
    raise FileNotFoundError(f"Error: The image file '{image_file}' was not found.")

# Load a pre-trained YOLOv8 model from Roboflow
model = get_model(model_id="myweapondataset2/1")

# Run inference on the chosen image
results = model.infer(image)[0]

# Convert inference results into Supervision Detections
detections = sv.Detections.from_inference(results)

# Create supervision annotators
bounding_box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()

# Annotate the image with results
annotated_image = bounding_box_annotator.annotate(scene=image, detections=detections)
annotated_image = label_annotator.annotate(scene=annotated_image, detections=detections)

# Display the annotated image
sv.plot_image(annotated_image)

# Optionally save the output image
cv2.imwrite("annotated_output.jpg", annotated_image)