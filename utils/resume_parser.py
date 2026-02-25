"""
Resume Parser - Extract text from PDF and DOCX files
"""

import os
import io
from PyPDF2 import PdfReader
from docx import Document

def extract_text_from_pdf(file_path):
    """
    Extract text from PDF file
    
    Args:
        file_path: Path to PDF file
        
    Returns:
        Extracted text as string
    """
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return ""

def extract_text_from_docx(file_path):
    """
    Extract text from DOCX file
    
    Args:
        file_path: Path to DOCX file
        
    Returns:
        Extracted text as string
    """
    try:
        doc = Document(file_path)
        text = ""
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text
    except Exception as e:
        print(f"Error extracting DOCX: {e}")
        return ""

def extract_text(file_path):
    """
    Extract text from any supported file format
    
    Args:
        file_path: Path to file
        
    Returns:
        Extracted text as string
    """
    _, ext = os.path.splitext(file_path)
    ext = ext.lower()
    
    if ext == '.pdf':
        return extract_text_from_pdf(file_path)
    elif ext in ['.docx', '.doc']:
        return extract_text_from_docx(file_path)
    elif ext == '.txt':
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    else:
        return ""

def extract_text_from_upload(file_storage):
    """
    Extract text from uploaded file
    
    Args:
        file_storage: Flask file storage object
        
    Returns:
        Extracted text as string
    """
    try:
        filename = file_storage.filename
        _, ext = os.path.splitext(filename)
        ext = ext.lower()
        
        if ext == '.pdf':
            # Save temporarily to extract
            with io.BytesIO(file_storage.read()) as f:
                reader = PdfReader(f)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() + "\n"
                return text
        elif ext in ['.docx', '.doc']:
            # Save temporarily to extract
            with io.BytesIO(file_storage.read()) as f:
                doc = Document(f)
                text = ""
                for para in doc.paragraphs:
                    text += para.text + "\n"
                return text
        else:
            return ""
    except Exception as e:
        print(f"Error extracting text from upload: {e}")
        return ""
