#  Budget Speech Analysis with Agentic RAG & Data Science

##  Project Overview

This project implements a comprehensive **Budget Speech Analysis System** that combines **Agentic Retrieval-Augmented Generation (RAG)** with advanced **Data Science techniques**. Using **Llama 3.3-70B** model via **GROQ API**, the system provides intelligent document analysis, statistical insights, machine learning predictions, and interactive visualizations for budget documents.

##  Key Features

### **Core RAG Capabilities**
- **Document Processing**: Loads and processes PDF documents (specifically budget speeches)
- **Intelligent Text Splitting**: Uses RecursiveCharacterTextSplitter for semantic chunking
- **Vector Database**: ChromaDB for efficient similarity search
- **Agentic Behavior**: Combines document retrieval with web scraping capabilities
- **Multi-tool Integration**: Document retriever + economic data + news fetcher tools
- **GROQ Integration**: Fast inference with Llama 3.3-70B model

### **Data Science Features**
- **Statistical Analysis**: Comprehensive statistical analysis with correlation matrices
- **Machine Learning**: Linear regression for budget allocation predictions
- **Data Visualization**: Interactive dashboards with Plotly and Matplotlib
- **Word Cloud Generation**: Visual representation of key budget themes
- **Sectoral Analysis**: Detailed analysis of budget allocations across sectors
- **Trend Analysis**: Year-over-year growth and trend detection
- **Report Generation**: Automated Excel reports with multiple analysis sheets
- **Interactive Dashboards**: Comprehensive visualization dashboards

##  Architecture

### Standard RAG vs Agentic RAG

| Component       | Standard RAG             | Agentic RAG                    |
|-----------------|--------------------------|--------------------------------|
| **Data Source** | Static documents only    | Documents + Real-time web data |
| **Retrieval**   | Vector similarity search | Multi-source retrieval         |
| **Tools**       | Single retriever         | Multiple specialized tools     |
| **Behavior**    | Reactive                 | Proactive with tool selection  |

### System Components

1. **Document Loader**: PyPDFLoader for PDF processing
2. **Text Splitter**: RecursiveCharacterTextSplitter (800 chars, 200 overlap)
3. **Embeddings**: HuggingFace all-MiniLM-L6-v2
4. **Vector Store**: ChromaDB with persistence
5. **LLM**: Llama 3.3-70B via GROQ API
6. **Agent**: CHAT_ZERO_SHOT_REACT_DESCRIPTION agent type
7. **Tools**: Document Retriever + Web Fetcher

##  Project Structure

```
Agentic Rag llama GROQ/
├── AGENTIC_RAG_llama_GROQ.ipynb    # Main Jupyter notebook
├── budget_speech.pdf               # Budget speech document
└── README.md                       # This file
```

##  Installation & Setup

### Prerequisites

- Python 3.13
- GROQ API key
- Internet connection for web scraping

### Required Packages

```bash
# Core RAG and LLM packages
pip install langchain langchain-groq langchain-community
pip install pypdf chromadb beautifulsoup4 requests
pip install langchain-huggingface

# Data Science and Visualization packages
pip install pandas numpy matplotlib seaborn
pip install plotly wordcloud scikit-learn
pip install openpyxl  # For Excel export
```

### Environment Setup

1. **Get GROQ API Key**:
   - Visit [GROQ Console](https://console.groq.com/)
   - Create an account and generate an API key

2. **Configure API Key**:
   ```python
   groq_api = "YOUR_GROQ_API_KEY_HERE"
   ```

##  Usage Guide

### 1. Basic RAG Setup

```python
# Initialize GROQ LLM
from langchain_groq import ChatGroq

llm = ChatGroq(
    api_key=groq_api,
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    max_tokens=512
)

# Load PDF document
from langchain.document_loaders import PyPDFLoader
loader = PyPDFLoader("budget_speech.pdf")
documents = loader.load()

# Split documents
from langchain.text_splitter import RecursiveCharacterTextSplitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=200
)
docs = splitter.split_documents(documents)
```

### 2. Vector Database Setup

```python
# Create embeddings and vector store
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectordb = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
)
retriever = vectordb.as_retriever(search_kwargs={"k": 10})
```

### 3. Agentic RAG Implementation

```python
# Define tools
from langchain.agents import initialize_agent, Tool, AgentType

# Document retriever tool
retriever_tool = Tool(
    name="Document Retriever",
    func=lambda q: retrieval_qa.run(q),
    description="Answer queries using budget speech documents."
)

# Web fetcher tool (for real-time data)
trainer_tool = Tool(
    name="Web Fetcher",
    func=fetch_data_from_web,
    description="Fetch real-time information from web sources."
)

# Initialize agent
tools = [retriever_tool, trainer_tool]
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)
```

### 4. Query Examples

```python
# Standard RAG query
query = "What are the key budget allocations mentioned in the speech?"
response = retrieval_qa.run(query)

# Agentic RAG query (combines document + web data)
query = "What are the latest economic indicators related to the budget?"
response = agent.run(f"Question: {query}")
```

##  Configuration Options

### Text Splitting Strategies

| Method                           | Chunk Size | Overlap | Use Case       |
|----------------------------------|------------|---------|----------------|
|**RecursiveCharacterTextSplitter**| 800        | 200     |Budget documents|
| **CharacterTextSplitter**        | 500        | 50      |Simple text splitting |

### Chain Types

| Type           | Description               | Best For             |
|----------------|---------------------------|----------------------|
| **Stuff**      |All docs in one prompt     | Small documents      |
| **Map Reduce** |Process each doc separately| Large documents      |
| **Refine**     |Iterative refinement       | High accuracy needed |
| **Map Rerank** |Rank and select best       | Precision over recall|

### Retrieval Strategies

| Type                 | Data Sources       | Use Case              |
|----------------------|--------------------|-----------------------|
| **VectorDBQA**       |Vector database only| Semantic similarity   |
| **RetrievalQA**      | Single source      | Focused queries       |
| **Multi-RetrievalQA**| Multiple sources   | Comprehensive analysis|

##  Budget Speech Analysis Features

### Document Processing
- **Multi-page Support**: Handles complex budget documents
- **Metadata Extraction**: Preserves page numbers and document structure
- **Semantic Chunking**: Maintains context across budget sections

### Query Capabilities
- **Financial Analysis**: Budget allocations, spending priorities
- **Policy Questions**: Economic policies, tax reforms
- **Sectoral Analysis**: Healthcare, education, infrastructure budgets
- **Comparative Analysis**: Year-over-year budget changes

### Agentic Enhancements
- **Real-time Data**: Combines historical budget data with current economic indicators
- **Multi-source Verification**: Cross-references document claims with external sources
- **Contextual Responses**: Provides comprehensive answers with proper citations

##  Example Queries

### Budget-Specific Questions
```
"What are the major infrastructure investments in this budget?"
"How much is allocated for healthcare sector?"
"What are the tax policy changes mentioned?"
"Compare education spending with previous year"
```

### Economic Analysis
```
"What are the key economic growth projections?"
"How does this budget address inflation concerns?"
"What fiscal measures are proposed for economic recovery?"
```

##  Troubleshooting

### Common Issues

1. **GROQ API Rate Limits**:
   - Solution: Implement retry logic with exponential backoff
   - Monitor usage in GROQ console

2. **PDF Loading Errors**:
   - Ensure PyPDF is installed:
   - Check PDF file path and permissions

3. **ChromaDB Issues**:
   - Clear existing database: 
   - Recreate vector store

4. **Memory Issues**:
   - Reduce chunk size for large documents
   - Use Map Reduce chain type for processing

### Performance Optimization

- **Chunk Size**: Adjust based on document complexity (400-1000 chars)
- **Retrieval Count**: Optimize k parameter (5-15 chunks)
- **Temperature**: Lower for factual queries (0.1-0.3)
- **Max Tokens**: Adjust based on response length needs

##  Performance Metrics

- **Response Time**: ~2-5 seconds per query
- **Accuracy**: High for factual budget information
- **Scalability**: Handles documents up to 100+ pages
- **Memory Usage**: ~500MB for typical budget document

##  Future Enhancements

- [ ] Multi-document comparison capabilities
- [ ] Advanced ML models (Random Forest, XGBoost) for predictions
- [ ] Real-time economic data integration via APIs
- [ ] Multi-language support for budget documents
- [ ] Advanced financial analysis tools (NPV, IRR calculations)
- [ ] Web dashboard with Streamlit/Dash
- [ ] Automated report scheduling
- [ ] Integration with government budget APIs
- [ ] Sentiment analysis of budget speeches
- [ ] Time series forecasting with ARIMA/LSTM models

##  License

This project is licensed under the **MIT License** - see the [LICENSE] file for details.

### Key Points:
-  **Free to use** for personal and commercial projects
-  **Modify and distribute** as needed
-  **Educational and research** purposes encouraged
-  **API Compliance**: Must comply with GROQ API terms of service
-  **Data Rights**: Users responsible for document copyright compliance
-  **No Warranty**: Software provided "as is" without guarantees

### Third-Party Dependencies:
- LangChain packages: Apache License 2.0
- Data science libraries: BSD/MIT licenses
- GROQ API: Subject to GROQ Terms of Service
- Hugging Face: Subject to HF Terms of Service

##  Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request



### **Technical Skills Demonstrated**
- **Natural Language Processing**: Document processing, text extraction, semantic analysis
- **Machine Learning**: Linear regression, predictive modeling, statistical analysis
- **Data Visualization**: Interactive dashboards, statistical plots, word clouds
- **Data Engineering**: ETL processes, data cleaning, structured data extraction
- **API Integration**: GROQ API, web scraping, real-time data fetching
- **Report Generation**: Automated Excel reports, comprehensive analysis summaries

### **Business Impact**
- **Policy Analysis**: Provides insights for government budget decisions
- **Economic Research**: Supports academic and professional economic research
- **Investment Analysis**: Helps investors understand fiscal policy implications
- **Public Understanding**: Makes complex budget information accessible

### **Portfolio Highlights**
-  **End-to-End**: From data ingestion to insights delivery
-  **Advanced Analytics**: Statistical analysis, ML predictions, trend analysis
-  **Interactive Visualizations**: Professional-grade dashboards and charts
-  **Scalable Architecture**: Modular design for easy extension
-  **Real-World Application**: Practical use case with business value
-  **Technical Documentation**: Comprehensive README and code comments



**Note**: This system is designed for budget speech analysis and can be adapted for other financial and policy documents. The agentic approach makes it particularly suitable for complex queries requiring both historical document analysis and real-time data integration.