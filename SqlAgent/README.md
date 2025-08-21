# SQL Agent with Google Gemini AI

A natural language SQL query interface using Google's Gemini AI and LangChain. Ask questions about your database in plain English and get accurate answers!

## 🚀 Quick Start

### Method 1: One-Command Setup (Recommended)
```bash
# Windows
start.bat

# Linux/Mac
python start.py
```

### Method 2: Manual Setup
1. **Clone and Setup**
   ```bash
   git clone <repository-url>
   cd SqlAgent
   ```

2. **Configure API Key**
   ```bash
   # Copy template and edit with your API key
   cp .env.template .env
   # Edit .env file and replace 'your_google_api_key_here' with your actual key
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize Database**
   ```bash
   python setup_database.py
   ```

5. **Start Jupyter**
   ```bash
   jupyter notebook
   ```

## 📋 Three Notebook Approaches Available

### 1. **Simple NLP Output** (`sql_agent_simple.ipynb`)
- Clean natural language responses
- Fast and lightweight
- Perfect for conversational queries
- Self-contained with minimal complexity

### 2. **DataFrame Analysis** (`sql_agent_dataframe.ipynb`)
- Returns structured pandas DataFrames
- Ready for data analysis and visualization
- Export to CSV/Excel capabilities
- Advanced data manipulation tools

### 3. **Modular Architecture** (`sql_agent_modular.ipynb`) ⭐ **Professional**
- Imports configuration from external `config.py`
- Uses reusable `SQLAgent` class from `sql_agent.py`
- Production-ready, enterprise-grade structure
- Easy maintenance and scalability
- Best practices for software development

## 💡 Example Usage

```python
# 1. Simple NLP approach (sql_agent_simple.ipynb)
answer = ask_database("How many employees do we have?")
print(answer)  # "There are 10 employees in the database."

# 2. DataFrame approach (sql_agent_dataframe.ipynb)
df = query_to_dataframe("Show me all employees with salary > 80000")
print(df.head())  # Displays formatted table

# 3. Modular approach (sql_agent_modular.ipynb)
from config import DB_URI, GOOGLE_API_KEY
from sql_agent import SQLAgent

agent = SQLAgent()
result = agent.query("What is the average salary by department?")
```

## 📁 Clean Project Structure

```
SqlAgent/
├── 📄 .env                       # Your API keys (create from template)
├── 📄 .env.template              # Environment template
├── 📄 .gitignore                 # Git exclusions
├── 📄 config.py                  # Configuration settings
├── 📄 setup_database.py          # Database initialization
├── 📄 sql_agent.py               # Core agent implementation
├── 📄 requirements.txt           # Essential dependencies only
├── 📄 start.py                   # One-command setup script
├── 📄 start.bat                  # Windows quick start
├── 📄 README.md                  # This file
├── 📁 data/
│   ├── 📄 .gitkeep               # Ensures directory tracking
│   └── 📄 sample.db              # SQLite database (auto-generated)
└── 📁 notebook/
    ├── 📓 sql_agent_simple.ipynb      # Simple NLP queries
    ├── 📓 sql_agent_dataframe.ipynb   # DataFrame outputs  
    └── 📓 sql_agent_modular.ipynb     # Modular architecture ⭐
```

## 🛠️ Features

- **Natural Language Queries**: Ask questions in plain English
- **Multiple Output Formats**: Text answers or structured DataFrames
- **Three Notebook Approaches**: Simple, DataFrame, and Modular architectures
- **Professional Architecture**: Modular design with reusable components
- **Sample Database**: Pre-loaded with employees, departments, and projects
- **Export Capabilities**: Save results to CSV or Excel
- **Performance Optimized**: Fast responses with efficient processing
- **Error Handling**: Robust error management and query validation
- **Configuration Management**: Centralized settings in `config.py`
- **Production Ready**: Enterprise-grade modular structure

## 🔧 Configuration

Edit `config.py` to customize:
- Database path and connection settings
- AI model configuration (temperature, model name)
- Query limits and display options
- Environment-specific settings

The modular architecture allows you to:
- Centralize all configuration in one file
- Use the same settings across multiple notebooks
- Easily switch between development and production environments
- Import and reuse the SQLAgent class in other projects

## 📊 Sample Questions

- "How many employees are in each department?"
- "Who are the top 5 highest paid employees?"
- "What projects are currently running?"
- "Show me employees hired in 2022"
- "Which department has the largest budget?"

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

## 🎮 Getting Started

### Recommended Approach: Modular Architecture
```bash
# 1. Quick setup
python start.py

# 2. Open Jupyter and navigate to the modular notebook
jupyter notebook notebook/sql_agent_modular.ipynb
```

### Alternative Approaches
```bash
# For simple NLP queries
jupyter notebook notebook/sql_agent_simple.ipynb

# For DataFrame analysis
jupyter notebook notebook/sql_agent_dataframe.ipynb
```

## 🏗️ Architecture Benefits

### **Modular Approach Advantages:**
- ✅ **Separation of Concerns**: Configuration, logic, and usage are separated
- ✅ **Reusable Components**: Core logic can be used in other projects
- ✅ **Easy Maintenance**: Changes to config don't require notebook edits
- ✅ **Professional Structure**: Follows software engineering best practices
- ✅ **Version Control Friendly**: External modules track changes better

### **When to Use Each Approach:**

| Approach | Best For | Use Case |
|----------|----------|----------|
| **Simple** | Quick queries, demos | "I just want to ask database questions" |
| **DataFrame** | Data analysis, reports | "I need structured data for analysis" |
| **Modular** | Production, teams | "I want enterprise-grade architecture" |

## 🛡️ Safety Features

- **Read-Only Operations**: Only SELECT queries allowed
- **Query Validation**: Dangerous keywords blocked  
- **Row Limits**: Automatic LIMIT clause addition
- **Input Sanitization**: SQL injection prevention
- **Error Handling**: Graceful error management
- **Configuration Validation**: Checks for required settings

## 📊 Sample Database

Includes a sample SQLite database with realistic data:

- **employees** (10 records): Employee information with salaries
- **departments** (5 records): Department data with budgets
- **projects** (5 records): Project information with timelines

## 💡 Example Questions

Try these natural language questions:

- "Show me all employees in the Engineering department"
- "What is the average salary by department?"
- "Which employee has the highest salary?"
- "How many projects are currently running?"
- "Show me departments with budget over $200,000"
- "Which employees were hired in 2022?"

## 🔧 Advanced Features

- **Query Explanation**: Get plain English explanations of generated SQL
- **Performance Analysis**: Query execution time and optimization suggestions
- **Schema Inspection**: Automatic database schema understanding
- **Rich Formatting**: Beautiful output with tables and syntax highlighting
- **Multiple Backends**: Support for various database types

## 📦 Dependencies

Essential dependencies (streamlined from 15+ to 7 core packages):

- **langchain**: Framework for building AI applications
- **langchain-google-genai**: Google Gemini model integration  
- **langchain-community**: Community extensions for LangChain
- **python-dotenv**: Environment variable management
- **pandas**: Data manipulation and analysis (for DataFrame notebook)
- **jupyter**: Interactive notebook environment
- **sqlalchemy**: Database toolkit and ORM

## 🔑 Environment Configuration

The project uses environment variables for secure configuration:

```bash
# Required - Add to .env file
GOOGLE_API_KEY=your_google_api_key_here

# Optional (defaults provided in config.py)
SQLITE_DB_PATH=./data/sample.db
MODEL_NAME=gemini-1.5-flash
TEMPERATURE=0
DEFAULT_LIMIT=100
```

## 🐛 Troubleshooting

### Common Issues:

1. **Missing API Key**: 
   - Copy `.env.template` to `.env`
   - Add your Google API key to `.env`

2. **Database Error**: 
   - Run `python setup_database.py` to recreate database
   - Check that `data/sample.db` exists

3. **Import Error**: 
   - Ensure you're in the project directory
   - Check that all dependencies are installed: `pip install -r requirements.txt`

4. **Notebook Issues**:
   - Try restarting the Jupyter kernel
   - Run cells in order from top to bottom
   - Check the notebook's cell outputs for specific errors

### Getting Help:

- Check the three different notebook approaches for your use case
- Review error messages in notebook cell outputs
- Ensure configuration is properly set in `config.py` and `.env`

## 🚀 Production Considerations

For production deployment:

- **Security**: Use read-only database connections
- **Performance**: Implement query caching and connection pooling
- **Monitoring**: Add proper logging and error tracking
- **Scalability**: Consider using database read replicas
- **Configuration**: Use environment-specific config files
- **Testing**: Unit test the SQLAgent class separately

## 🎉 Get Started Now

Your SQL Agent is ready! Choose your preferred approach:

```bash
# One-command setup
python start.py

# Then choose your notebook:
# 🚀 Professional: notebook/sql_agent_modular.ipynb
# 📊 Analysis: notebook/sql_agent_dataframe.ipynb  
# 💬 Simple: notebook/sql_agent_simple.ipynb
```
