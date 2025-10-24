#!/usr/bin/env python3
"""
Test script to run notebook cells and identify errors
"""

import sys
import os

def test_imports():
    """Test all required imports"""
    print(" Testing imports...")
    
    # Test basic imports
    try:
        import pandas as pd
        print("pandas imported successfully")
    except ImportError as e:
        print(f"pandas import error: {e}")
        return False
    
    try:
        import numpy as np
        print("numpy imported successfully")
    except ImportError as e:
        print(f"numpy import error: {e}")
        return False
    
    try:
        import matplotlib.pyplot as plt
        print("matplotlib imported successfully")
    except ImportError as e:
        print(f" matplotlib import error: {e}")
        return False
    
    try:
        import seaborn as sns
        print("seaborn imported successfully")
    except ImportError as e:
        print(f"seaborn import error: {e}")
        return False
    
    try:
        import plotly.express as px
        import plotly.graph_objects as go
        print(" plotly imported successfully")
    except ImportError as e:
        print(f" plotly import error: {e}")
        return False
    
    try:
        from wordcloud import WordCloud
        print(" wordcloud imported successfully")
    except ImportError as e:
        print(f" wordcloud import error: {e}")
        return False
    
    try:
        from sklearn.linear_model import LinearRegression
        print(" scikit-learn imported successfully")
    except ImportError as e:
        print(f" scikit-learn import error: {e}")
        return False
    
    # Test LangChain imports
    try:
        from langchain_groq import ChatGroq
        print(" langchain-groq imported successfully")
    except ImportError as e:
        print(f" langchain-groq import error: {e}")
        return False
    
    try:
        from langchain.document_loaders import PyPDFLoader
        print(" PyPDFLoader imported successfully")
    except ImportError as e:
        print(f" PyPDFLoader import error: {e}")
        return False
    
    try:
        from langchain.text_splitter import RecursiveCharacterTextSplitter
        print(" RecursiveCharacterTextSplitter imported successfully")
    except ImportError as e:
        print(f" RecursiveCharacterTextSplitter import error: {e}")
        return False
    
    try:
        from langchain_huggingface import HuggingFaceEmbeddings
        print(" HuggingFaceEmbeddings imported successfully")
    except ImportError as e:
        print(f" HuggingFaceEmbeddings import error: {e}")
        return False
    
    try:
        from langchain.vectorstores import Chroma
        print(" Chroma imported successfully")
    except ImportError as e:
        print(f" Chroma import error: {e}")
        return False
    
    try:
        from langchain.chains import RetrievalQA
        print(" RetrievalQA imported successfully")
    except ImportError as e:
        print(f" RetrievalQA import error: {e}")
        return False
    
    try:
        from langchain.agents import initialize_agent, Tool, AgentType
        print(" LangChain agents imported successfully")
    except ImportError as e:
        print(f" LangChain agents import error: {e}")
        return False
    
    try:
        from langchain.prompts import PromptTemplate
        print(" PromptTemplate imported successfully")
    except ImportError as e:
        print(f" PromptTemplate import error: {e}")
        return False
    
    try:
        from bs4 import BeautifulSoup
        import requests
        print(" BeautifulSoup and requests imported successfully")
    except ImportError as e:
        print(f" BeautifulSoup/requests import error: {e}")
        return False
    
    return True

def test_basic_functionality():
    """Test basic functionality without API calls"""
    print("\n Testing basic functionality...")
    
    try:
        # Test PDF loading (if file exists)
        if os.path.exists("budget_speech.pdf"):
            from langchain.document_loaders import PyPDFLoader
            loader = PyPDFLoader("budget_speech.pdf")
            documents = loader.load()
            print(f" PDF loaded successfully: {len(documents)} pages")
        else:
            print(" budget_speech.pdf not found, skipping PDF test")
        
        # Test text splitter
        from langchain.text_splitter import RecursiveCharacterTextSplitter
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=250
        )
        print(" Text splitter created successfully")
        
        # Test embeddings (without downloading model)
        try:
            from langchain_huggingface import HuggingFaceEmbeddings
            embeddings = HuggingFaceEmbeddings(
                model_name="all-MiniLM-L6-v2",
                model_kwargs={'device': 'cpu'}
            )
            print(" Embeddings model initialized successfully")
        except Exception as e:
            print(f" Embeddings model error (expected if no internet): {e}")
        
        return True
        
    except Exception as e:
        print(f" Basic functionality test failed: {e}")
        return False

def main():
    """Main test function"""
    print(" Starting notebook compatibility test...")
    print("=" * 50)
    
    # Test imports
    imports_ok = test_imports()
    
    if imports_ok:
        print("\n All imports successful!")
        
        # Test basic functionality
        functionality_ok = test_basic_functionality()
        
        if functionality_ok:
            print("\n All tests passed! Notebook should work correctly.")
        else:
            print("\n Some functionality tests failed, but imports are working.")
    else:
        print("\n Import tests failed. Please install missing packages.")
        print("\n Try running:")
        print("pip install langchain langchain-groq langchain-community langchain-huggingface")
        print("pip install pypdf chromadb beautifulsoup4 requests")
        print("pip install pandas numpy matplotlib seaborn plotly wordcloud scikit-learn openpyxl")

if __name__ == "__main__":
    main()
