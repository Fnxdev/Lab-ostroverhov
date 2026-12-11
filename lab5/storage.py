

def load_text(path):
    with open(path, "r", encoding="UTF-8") as file:
        content = file.read()
        return content

    
def save_report(path, text):
    with open(path, "w", encoding="UTF-8") as file:
        file.write(text)
        
    