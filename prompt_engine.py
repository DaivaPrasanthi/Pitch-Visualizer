def enhance_prompt(sentence, style="digital art"):
    
    prompt = f"""
    cinematic illustration, {style}, highly detailed scene showing:
    {sentence}. dramatic lighting, expressive characters,
    professional concept art, vibrant colors
    """
    
    return prompt