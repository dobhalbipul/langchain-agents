import os
import sys
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain.agents import AgentType
from dotenv import load_dotenv

# Disable rich formatting in Jupyter
import warnings
warnings.filterwarnings('ignore')

# Disable any rich console that might be imported by dependencies
os.environ['NO_COLOR'] = '1'

# Load environment variables from the project root
project_root = Path(__file__).parent
load_dotenv(project_root / '.env')

from config import DB_URI, GOOGLE_API_KEY, MODEL_NAME, TEMPERATURE, DEFAULT_LIMIT, MAX_DISPLAY_ROWS

class SQLAgent:
    """Natural language SQL query interface using Gemini AI."""
    
    def __init__(self):
        self.db = None
        self.agent = None
        self._setup_database()
        self._setup_agent()
    
    def _setup_database(self):
        """Initialize database connection."""
        try:
            self.db = SQLDatabase.from_uri(DB_URI)
            sys.stdout.write("✅ Database connected\n")
            sys.stdout.flush()
        except Exception as e:
            sys.stdout.write(f"❌ Database error: {e}\n")
            sys.stdout.flush()
            raise
    
    def _setup_agent(self):
        """Initialize Gemini agent."""
        try:
            # Debug: Check API key
            sys.stdout.write(f"🔑 API Key available: {'✅' if GOOGLE_API_KEY else '❌'}\n")
            sys.stdout.flush()
            if GOOGLE_API_KEY:
                sys.stdout.write(f"🔑 API Key length: {len(GOOGLE_API_KEY)} characters\n")
                sys.stdout.flush()
            
            if not GOOGLE_API_KEY:
                raise ValueError("Google API key not found. Please set GOOGLE_API_KEY in your .env file.")
            
            llm = ChatGoogleGenerativeAI(
                model=MODEL_NAME,
                temperature=TEMPERATURE,
                google_api_key=GOOGLE_API_KEY
            )
            
            self.agent = create_sql_agent(
                llm=llm,
                db=self.db,
                agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
                verbose=False,  # Disable verbose to remove colored output
                handle_parsing_errors=True
            )
            
            sys.stdout.write("✅ Agent initialized\n")
            sys.stdout.flush()
        except Exception as e:
            sys.stdout.write(f"❌ Agent error: {e}\n")
            sys.stdout.flush()
            raise
    
    def query(self, question: str) -> dict:
        """Execute natural language query."""
        try:
            sys.stdout.write(f"\n📝 Query: {question}\n")
            sys.stdout.flush()
            result = self.agent.invoke({"input": question})
            sys.stdout.write("✅ Success\n")
            sys.stdout.flush()
            return result
        except Exception as e:
            sys.stdout.write(f"❌ Query failed: {e}\n")
            sys.stdout.flush()
            return {"error": str(e)}
    
    def show_schema(self):
        """Display database schema."""
        schema_info = self.db.get_table_info()
        sys.stdout.write("📋 Database Schema:\n")
        sys.stdout.write("-" * 50 + "\n")
        sys.stdout.write(schema_info + "\n")
        sys.stdout.write("-" * 50 + "\n")
        sys.stdout.flush()
    
    def show_tables(self):
        """Display available tables."""
        tables = self.db.get_usable_table_names()
        sys.stdout.write(f"📊 Available Tables: {', '.join(tables)}\n")
        sys.stdout.flush()

if __name__ == "__main__":
    agent = SQLAgent()
    agent.show_tables()
    agent.show_schema()
