import psycopg2
from decimal import Decimal

# Replace with your PostgreSQL credentials
DB_HOST = "localhost"
DB_NAME = "your_db_name"
DB_USER = "your_user"
DB_PASS = "your_password"

def connect_db():
    """Establishes and returns a connection to the PostgreSQL database."""
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )
        return conn
    except psycopg2.OperationalError as e:
        print(f"Database connection failed: {e}")
        return None

def fetch_transactions(transaction_type=None, sort_by=None):
    """
    Reads transactions from the database with optional filtering and sorting.
    
    Args:
        transaction_type (str, optional): 'Revenue' or 'Expense' to filter transactions.
        sort_by (str, optional): 'amount' or 'transaction_date' to sort transactions.
    
    Returns:
        list: A list of dictionaries, each representing a transaction.
    """
    conn = connect_db()
    if not conn:
        return []
    
    try:
        cur = conn.cursor()
        query = "SELECT * FROM transactions"
        params = []
        
        if transaction_type:
            query += " WHERE type = %s"
            params.append(transaction_type)
            
        if sort_by:
            if sort_by == 'amount':
                query += " ORDER BY amount DESC"
            elif sort_by == 'transaction_date':
                query += " ORDER BY transaction_date DESC"
        
        cur.execute(query, params)
        transactions = cur.fetchall()
        
        columns = [desc[0] for desc in cur.description]
        return [dict(zip(columns, row)) for row in transactions]
    except Exception as e:
        print(f"Error fetching transactions: {e}")
        return []
    finally:
        if conn:
            conn.close()

def get_aggregations():
    """
    Calculates and returns various aggregation metrics for business insights.
    
    Returns:
        dict: A dictionary containing 'total_count', 'total_revenue', and 'total_expense'.
    """
    conn = connect_db()
    if not conn:
        return {}
    
    try:
        cur = conn.cursor()
        
        # Total number of transactions
        cur.execute("SELECT COUNT(*) FROM transactions")
        total_count = cur.fetchone()[0]
        
        # Total revenue
        cur.execute("SELECT SUM(amount) FROM transactions WHERE type = 'Revenue'")
        total_revenue = cur.fetchone()[0] or Decimal('0.00')
        
        # Total expense
        cur.execute("SELECT SUM(amount) FROM transactions WHERE type = 'Expense'")
        total_expense = cur.fetchone()[0] or Decimal('0.00')
        
        return {
            "total_count": total_count,
            "total_revenue": total_revenue,
            "total_expense": total_expense
        }
    except Exception as e:
        print(f"Error getting aggregations: {e}")
        return {}
    finally:
        if conn:
            conn.close()