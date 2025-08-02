#!/usr/bin/env python3
"""
简单的PostgreSQL查询MCP服务
"""
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from fastmcp import FastMCP
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 从环境变量读取数据库配置
DB_CONFIG = {
    'host': os.getenv('DB_HOST'),
    'port': int(os.getenv('DB_PORT')),
    'database': os.getenv('DB_NAME'), 
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD')
}

# 检查必需的配置
required_vars = ['DB_HOST', 'DB_PORT', 'DB_NAME', 'DB_USER', 'DB_PASSWORD']
missing_vars = [var for var in required_vars if not os.getenv(var)]
if missing_vars:
    raise ValueError(f"缺少必需的数据库配置: {missing_vars}")

# 创建MCP服务
mcp = FastMCP("PostgreSQL查询服务")

def get_connection():
    """获取数据库连接"""
    return psycopg2.connect(**DB_CONFIG)

def _query_database_impl(sql: str) -> dict:
    """
    执行SQL查询的核心实现
    """
    try:
        with get_connection() as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(sql)
                
                # 如果是SELECT语句，返回结果
                if sql.strip().upper().startswith('SELECT'):
                    results = cur.fetchall()
                    return {
                        'success': True,
                        'data': [dict(row) for row in results],
                        'row_count': len(results)
                    }
                else:
                    # 其他语句返回影响的行数
                    return {
                        'success': True,
                        'message': f'执行成功，影响 {cur.rowcount} 行'
                    }
                    
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }

@mcp.tool
def query_database(sql: str) -> dict:
    """
    执行SQL查询
    
    Args:
        sql: 要执行的SQL语句
        
    Returns:
        查询结果
    """
    return _query_database_impl(sql)

@mcp.tool
def list_tables() -> dict:
    """
    列出数据库中的所有表
    
    Returns:
        表名列表
    """
    sql = """
    SELECT table_name 
    FROM information_schema.tables 
    WHERE table_schema = 'public'
    ORDER BY table_name
    """
    return _query_database_impl(sql)

@mcp.tool
def describe_table(table_name: str) -> dict:
    """
    查看表结构
    
    Args:
        table_name: 表名
        
    Returns:
        表结构信息
    """
    sql = f"""
    SELECT 
        c.column_name,
        c.data_type,
        c.is_nullable,
        c.column_default,
        COALESCE(pgd.description, '') as column_comment
    FROM information_schema.columns c
    LEFT JOIN pg_class pgc ON pgc.relname = c.table_name
    LEFT JOIN pg_namespace pgn ON pgn.oid = pgc.relnamespace 
    LEFT JOIN pg_attribute pga ON pga.attrelid = pgc.oid AND pga.attname = c.column_name
    LEFT JOIN pg_description pgd ON pgd.objoid = pgc.oid AND pgd.objsubid = pga.attnum
    WHERE c.table_name = '{table_name}' 
    AND c.table_schema = 'public'
    AND pgn.nspname = 'public'
    ORDER BY c.ordinal_position
    """
    return _query_database_impl(sql)

@mcp.tool
def get_table_comment(table_name: str) -> dict:
    """
    获取表的注释
    
    Args:
        table_name: 表名
        
    Returns:
        表注释信息
    """
    sql = f"""
    SELECT 
        pgc.relname as table_name,
        COALESCE(pgd.description, '') as table_comment
    FROM pg_class pgc
    LEFT JOIN pg_namespace pgn ON pgn.oid = pgc.relnamespace
    LEFT JOIN pg_description pgd ON pgd.objoid = pgc.oid AND pgd.objsubid = 0
    WHERE pgc.relname = '{table_name}' 
    AND pgn.nspname = 'public'
    AND pgc.relkind = 'r'
    """
    return _query_database_impl(sql)

if __name__ == "__main__":
    mcp.run()