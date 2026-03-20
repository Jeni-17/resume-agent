import os
from parser import extract_text

def load_resumes(folder_path):
    resumes = {}
    for file in os.listdir(folder_path):
        path = os.path.join(folder_path, file)
        resumes[file] = extract_text(path)
    return resumes
# (Optional file – kept for extensibility)
def clean_text(text):
    return text.strip()