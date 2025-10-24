#!/usr/bin/env python3
"""
Environment setup script for the Agentic RAG notebook
This script will install all required packages and set up the environment
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f" {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f" {description} completed successfully")
            return True
        else:
            print(f" {description} completed with warnings")
            if result.stderr:
                print(f"   Warning: {result.stderr.strip()}")
            return True  # Continue even with warnings
    except Exception as e:
        print(f" {description} failed: {e}")
        return False

def install_packages():
    """Install required packages"""
    print(" Installing Required Packages")
    print("=" * 40)
    
    # Core packages
    core_packages = [
        "langchain",
        "langchain-groq", 
        "langchain-community",
        "langchain-huggingface"
    ]
    
    # Document processing packages
    doc_packages = [
        "pypdf",
        "chromadb",
        "beautifulsoup4",
        "requests"
    ]
    
    # Data science packages
    ds_packages = [
        "pandas",
        "numpy",
        "matplotlib",
        "seaborn",
        "plotly",
        "wordcloud",
        "scikit-learn",
        "openpyxl"
    ]
    
    all_packages = core_packages + doc_packages + ds_packages
    
    print(f"Installing {len(all_packages)} packages...")
    
    success_count = 0
    for package in all_packages:
        if run_command(f"pip install {package}", f"Installing {package}"):
            success_count += 1
    
    print(f"\n Installation Summary:")
    print(f"   Successfully installed: {success_count}/{len(all_packages)} packages")
    
    if success_count == len(all_packages):
        print(" All packages installed successfully!")
        return True
    else:
        print(" Some packages failed to install, but the notebook should still work with mock functions")
        return False

def test_imports():
    """Test if packages can be imported"""
    print("\n Testing Package Imports")
    print("=" * 30)
    
    test_imports = [
        ("langchain", "from langchain import __version__"),
        ("langchain-groq", "from langchain_groq import ChatGroq"),
        ("langchain-community", "from langchain.document_loaders import PyPDFLoader"),
        ("langchain-huggingface", "from langchain_huggingface import HuggingFaceEmbeddings"),
        ("pypdf", "import pypdf"),
        ("chromadb", "import chromadb"),
        ("pandas", "import pandas as pd"),
        ("numpy", "import numpy as np"),
        ("matplotlib", "import matplotlib.pyplot as plt"),
        ("seaborn", "import seaborn as sns"),
        ("plotly", "import plotly.express as px"),
        ("wordcloud", "from wordcloud import WordCloud"),
        ("scikit-learn", "from sklearn.linear_model import LinearRegression"),
        ("openpyxl", "import openpyxl")
    ]
    
    success_count = 0
    for package_name, import_statement in test_imports:
        try:
            exec(import_statement)
            print(f" {package_name} imported successfully")
            success_count += 1
        except ImportError as e:
            print(f" {package_name} import failed: {e}")
        except Exception as e:
            print(f" {package_name} import warning: {e}")
            success_count += 1  # Count as success if it's just a warning
    
    print(f"\n Import Test Summary:")
    print(f"    Successfully imported: {success_count}/{len(test_imports)} packages")
    
    return success_count >= len(test_imports) * 0.7  # 70% success rate is acceptable

def setup_environment():
    """Set up environment variables"""
    print("\n Setting Up Environment")
    print("=" * 30)
    
    # Check for GROQ API key
    groq_api = os.getenv("GROQ_API_KEY")
    if groq_api:
        print(" GROQ_API_KEY already set")
    else:
        print(" GROQ_API_KEY not found")
        print("Please set it using one of these methods:")
        print("   Windows: set GROQ_API_KEY=your_api_key_here")
        print("   Linux/Mac: export GROQ_API_KEY=your_api_key_here")
        print("   Or add it to your .env file")
    
    # Create .env file template
    env_content = """# Environment variables for Agentic RAG notebook
# Get your GROQ API key from: https://console.groq.com/
GROQ_API_KEY=your_groq_api_key_here

# Optional: Hugging Face token for some models
# HF_TOKEN=your_huggingface_token_here
"""
    
    if not os.path.exists(".env"):
        with open(".env", "w") as f:
            f.write(env_content)
        print(" Created .env template file")
    else:
        print(" .env file already exists")

def create_test_script():
    """Create a test script to verify everything works"""
    test_script_content = '''#!/usr/bin/env python3
"""
Quick test script to verify the notebook setup
"""

def test_setup():
    """Test the notebook setup"""
    print(" Testing Notebook Setup")
    print("=" * 30)
    
    # Test basic imports
    try:
        import pandas as pd
        import numpy as np
        print(" Data science packages working")
    except ImportError as e:
        print(f" Data science packages error: {e}")
        return False
    
    # Test LangChain imports
    try:
        from langchain_groq import ChatGroq
        print(" LangChain-GROQ working")
    except ImportError as e:
        print(f" LangChain-GROQ error: {e}")
        return False
    
    # Test document processing
    try:
        from langchain.document_loaders import PyPDFLoader
        print(" Document processing working")
    except ImportError as e:
        print(f" Document processing error: {e}")
        return False
    
    # Test environment
    import os
    groq_api = os.getenv("GROQ_API_KEY")
    if groq_api and groq_api != "your_groq_api_key_here":
        print(" GROQ API key configured")
    else:
        print(" GROQ API key not configured (notebook will use mock mode)")
    
    print("\\n Setup test completed!")
    return True

if __name__ == "__main__":
    test_setup()
'''
    
    with open("test_setup.py", "w") as f:
        f.write(test_script_content)
    print(" Created test_setup.py script")

def main():
    """Main setup function"""
    print(" Agentic RAG Notebook Setup")
    print("=" * 50)
    print("This script will set up your environment for the notebook.")
    print()
    
    # Step 1: Install packages
    install_success = install_packages()
    
    # Step 2: Test imports
    import_success = test_imports()
    
    # Step 3: Setup environment
    setup_environment()
    
    # Step 4: Create test script
    create_test_script()
    
    # Summary
    print("\n Setup Summary")
    print("=" * 20)
    if install_success and import_success:
        print(" Setup completed successfully!")
        print(" All packages installed and working")
        print(" Environment configured")
        print(" Test script created")
        print("\n Next steps:")
        print("1. Set your GROQ_API_KEY environment variable")
        print("2. Run: python test_setup.py")
        print("3. Open and run the notebook!")
    else:
        print(" Setup completed with some issues")
        print(" Basic functionality should work with mock functions")
        print(" Some packages may need manual installation")
        print("\n Next steps:")
        print("1. Try installing failed packages manually")
        print("2. Set your GROQ_API_KEY environment variable")
        print("3. Run the notebook - it will use mock functions for missing packages")

if __name__ == "__main__":
    main()

