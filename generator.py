def generate_app(brief: str) -> str:
    """
    Simulates an LLM-assisted app generator.
    Takes a brief and returns a basic HTML structure.
    """
    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Generated App</title>
</head>
<body>
    <h1>App based on: {brief}</h1>
    <p>This is a placeholder for the generated application.</p>
</body>
</html>
"""