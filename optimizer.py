import os 
from PIL import Image

# Input and output files/folders
INPUT_IMAGE = input ("Enter image filename: ")                # <-- your actual image file
OUTPUT_DIR = "output_images"
OUTPUT_IMAGE = os.path.join(OUTPUT_DIR, "optimized_input.jpg")  # keep same name in output

# Compression settings
MAX_WIDTH = 1200      # Resize width (maintains aspect ratio)
QUALITY = 75          # Compression quality (0–100)

# Create output directory if it doesn't exist
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)
    print(f"Created '{OUTPUT_DIR}' folder automatically.")

# Supported image formats
SUPPORTED_FORMATS = (".jpg", ".jpeg", ".png", ".webp")


def optimize_image(image_path, output_path):
    """
    Optimizes a single image by resizing and compressing it.
    """
    try:
        with Image.open(image_path) as img:
            # Convert image to RGB if required (for JPEG compatibility)
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")

            # Resize image while maintaining aspect ratio
            if img.width > MAX_WIDTH:
                aspect_ratio = img.height / img.width
                new_height = int(MAX_WIDTH * aspect_ratio)
                img = img.resize((MAX_WIDTH, new_height), Image.LANCZOS)

            # Save optimized image
            img.save(
                output_path,
                optimize=True,
                quality=QUALITY
            )

            print(f"Optimized: {os.path.basename(image_path)}")

    except Exception as e:
        print(f"Error processing {image_path}: {e}")


def main():
    """
    Main function to process the single image.
    """
    if not os.path.exists(INPUT_IMAGE):
        print(f"Input image '{INPUT_IMAGE}' does not exist.")
        return
    # Check if file is empty
    if os.path.getsize(INPUT_IMAGE) == 0:
        print(f"Error: '{INPUT_IMAGE}' is empty. Please use a valid image file.")
        return

    # Only process if the file has a supported format
    if not INPUT_IMAGE.lower().endswith(SUPPORTED_FORMATS):
        print(f"Unsupported image format: {INPUT_IMAGE}")
        return

    optimize_image(INPUT_IMAGE, OUTPUT_IMAGE)
    print("Image optimization completed.")


if __name__ == "__main__":
    main()