#!/usr/bin/env python3
"""
Test Neon PostgreSQL connection
"""

import psycopg2
from psycopg2.extras import RealDictCursor
import sys

def test_neon_connection():
    """Test connection to Neon PostgreSQL."""
    
    # Your Neon connection string
    neon_url = "postgresql://neondb_owner:npg_G2WdLy8hvxzm@ep-flat-scene-akkxdc6y-pooler.c-3.us-west-2.aws.neon.tech/todo?sslmode=require"
    
    print("🔍 Testing Neon PostgreSQL Connection...")
    print("=" * 60)
    
    try:
        # Connect to Neon
        print(f"Connecting to: {neon_url.split('@')[1]}")
        conn = psycopg2.connect(neon_url)
        
        # Create cursor
        cur = conn.cursor()
        
        # Test basic query
        cur.execute("SELECT version()")
        version = cur.fetchone()
        print(f"✅ Connected to PostgreSQL: {version[0]}")
        
        # List tables
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
        """)
        tables = cur.fetchall()
        
        if tables:
            print(f"📊 Found {len(tables)} tables:")
            for table in tables:
                print(f"   - {table[0]}")
        else:
            print("📊 No tables found (database is empty)")
            
        # Create test table if needed
        print("\n🔄 Testing table creation...")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS connection_test (
                id SERIAL PRIMARY KEY,
                message TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        print("✅ Test table created/verified")
        
        # Insert test data
        cur.execute("INSERT INTO connection_test (message) VALUES (%s)", 
                   ("Hello from Neon Test",))
        conn.commit()
        print("✅ Test data inserted")
        
        # Query test data
        cur.execute("SELECT * FROM connection_test ORDER BY created_at DESC LIMIT 5")
        rows = cur.fetchall()
        print(f"📝 Latest test entries: {len(rows)}")
        
        # Clean up
        cur.execute("DROP TABLE IF EXISTS connection_test")
        conn.commit()
        
        # Close connection
        cur.close()
        conn.close()
        
        print("\n" + "=" * 60)
        print("🎉 Neon PostgreSQL connection successful!")
        return True
        
    except Exception as e:
        print(f"\n❌ Connection failed: {e}")
        print("\n💡 Troubleshooting steps:")
        print("1. Check if Neon database is active")
        print("2. Verify connection string is correct")
        print("3. Check network/firewall settings")
        print("4. Try from neon.tech dashboard")
        print("5. Use local PostgreSQL as fallback")
        return False

def test_local_postgres():
    """Test local PostgreSQL fallback."""
    print("\n🔍 Testing Local PostgreSQL Fallback...")
    print("=" * 60)
    
    try:
        local_url = "postgresql://postgres:postgres@localhost:5432/todoapp"
        conn = psycopg2.connect(local_url)
        cur = conn.cursor()
        
        cur.execute("SELECT version()")
        version = cur.fetchone()
        print(f"✅ Local PostgreSQL: {version[0]}")
        
        cur.close()
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Local PostgreSQL not available: {e}")
        return False

if __name__ == "__main__":
    # Test Neon first
    neon_success = test_neon_connection()
    
    if not neon_success:
        print("\n⚠️  Neon connection failed, testing local fallback...")
        test_local_postgres()
    
    print("\n🔧 Quick fix: If Neon keeps failing, use local PostgreSQL:")
    print("1. Install Docker: https://www.docker.com/")
    print("2. Run: docker run --name postgres -e POSTGRES_PASSWORD=postgres -p 5432:5432 -d postgres:15")
    print("3. Update DATABASE_URL in config.py to: postgresql://postgres:postgres@localhost:5432/todoapp")