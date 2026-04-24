import fitz 
import tempfile


def extract_resume_text(file_path):
    text = ""
    try:
        pdf = fitz.open(file_path)
        for page in pdf:
            text += page.get_text()
    except Exception as e:
        text = "Could not read PDF"
    return text


def get_file_path(file):
    """
    Handles both:
    - InMemoryUploadedFile (small files)
    - TemporaryUploadedFile (large files)
    """

    try:
        # Large file → already on disk
        return file.temporary_file_path()
    except:
        # Small file → save temporarily
        temp = tempfile.NamedTemporaryFile(delete=False)
        for chunk in file.chunks():
            temp.write(chunk)
        temp.close()
        return temp.name


def extract_text_from_upload(file):
    """
    Directly use uploaded file (recommended)
    """

    file_path = get_file_path(file)
    return extract_resume_text(file_path)



def clean_text(text):
    """
    Optional: clean extracted text
    """
    return text.replace("\n", " ").strip()


def limit_text(text, max_chars=3000):
    """
    Prevents sending too large input to AI
    """
    return text[:max_chars]