from src.meme_generator import MemeGenerator

def get_available_templates():
    #Get list of available meme templates
    generator = MemeGenerator()
    return generator.list_templates()

def get_template_info(template_name):
    #Get template info (positions, etc.)
    generator = MemeGenerator()
    if template_name not in generator.templates:
        return None
    return {
        "name": template_name,
        "positions": len(generator.templates[template_name]["positions"]),
        "description": f"{template_name.replace('_', ' ').title()} meme template"
    }