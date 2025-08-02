#!/usr/bin/env python3
"""
简单测试PostgreSQL连接
"""
import os
import psycopg2
from psycopg2.extras import RealDictCursor

# 数据库配置
DB_CONFIG = {
    'host': os.getenv('DB_HOST'),
    'port': int(os.getenv('DB_PORT')),
    'database': os.getenv('DB_NAME'), 
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD')
}

def test_connection():
    """测试数据库连接"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        print("✅ 数据库连接成功")
        
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT version()")
            result = cur.fetchone()
            print(f"数据库版本: {result['version']}")
            
        conn.close()
        return True
    except Exception as e:
        print(f"❌ 连接失败: {e}")
        return False

def test_list_tables():
    """测试列出表"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
                ORDER BY table_name
            """)
            tables = cur.fetchall()
            print(f"✅ 找到 {len(tables)} 个表:")
            for table in tables:
                print(f"  - {table['table_name']}")
        conn.close()
    except Exception as e:
        print(f"❌ 列表失败: {e}")

if __name__ == "__main__":
    print("🧪 测试PostgreSQL连接...")
    if test_connection():
        test_list_tables()
    else:
        print("请检查数据库配置")