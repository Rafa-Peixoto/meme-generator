from PIL import Image, ImageDraw, ImageFont 
import requests
from io import BytesIO
import textwrap

class MemeGenerator:
    def __init__(self):
        # List of available templates
        self.templates = {
            "Drake": {
                "url": "https://i.imgflip.com/30b1gx.jpg",
                "positions": [(50,20), (50,260)],
                "box_height": 150
            },
            "distracted_boyfriend": {
                "url": "https://i.imgflip.com/1ur9b0.jpg",
                "positions": [(200, 50), (500, 80), (500, 280)],
                "box_height": 120
            },
            "expanding_brain": {
                "url": "https://i.imgflip.com/3pnmg.jpg",
                "positions": [(350, 20), (350, 80), (350, 140), (350, 200)],
                "box_height": 60
            }
        }

    def get_template_image(self, template_name):
        # Download the template image from the URL
        if template_name not it self.templates:
            raise ValueError(f"Template '{template_name}' not found")
        
        url = self.templates[template_name]["url"]
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        return Image.open(BytesIO(response.content))

    def add_text_to_image(self, image, texts, position, font_size=30):
        # Add text to the image
        draw = ImageDraw.Draw(image)

        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
        except (OSError, FileNotFoundError):
            font = ImageFont.load_default()
        
        for text, (x, y) in zip(texts, positions):
            wrapped_text = textwrap.fill(text, width=20)
            
            outline_range = 2
            for adj_x in range(-outline_range, outline_range + 1):
                for adj_y in range(-outline_range, outline_range + 1):
                    draw.text((x + adj_x, y + adj_y), wrapped_text, font=font, fill='black')
            
            draw.text((x, y), wrapped_text, font=font, fill='white')
        
        return image

    def generate(self, template_name, texts):
        # Generate meme with template and texts
        if not isinstance(texts, list) or len(texts) == 0:
            raise ValueError("texts must be a non-empty list")
        
        template_info = self.templates[template_name]
        
        image = self.get_template_image(template_name)
        
        if len(texts) > len(template_info["positions"]):
            raise ValueError(f"Too many texts for template '{template_name}'")
        
        image = self.add_text_to_image(image, texts, template_info["positions"][:len(texts)])
        
        return 
        
    def list_templates(self):
        # Return available templates
        return list(self.templates.keys())