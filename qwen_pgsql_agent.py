#!/usr/bin/env python3
"""
使用 Qwen Agent 调用 PostgreSQL MCP 服务
"""
import os
import sys
from pprint import pprint
from qwen_agent.agents import Assistant
from qwen_agent.gui import WebUI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def init_agent_service():
    """
    初始化 PostgreSQL 数据库助手服务
    """
    # 从环境变量读取 LLM 配置
    llm_cfg = {
        'model': os.getenv('LLM_MODEL'),
        'model_server': os.getenv('LLM_API_BASE'),
        'api_key': os.getenv('LLM_API_KEY'),
    }
    
    # 检查必需的 LLM 配置
    required_llm_vars = ['LLM_MODEL', 'LLM_API_BASE', 'LLM_API_KEY']
    missing_llm_vars = [var for var in required_llm_vars if not os.getenv(var)]
    if missing_llm_vars:
        raise ValueError(f"缺少必需的 LLM 配置: {missing_llm_vars}")
    
    # 系统提示词
    system_message = """
你是一个专业的 PostgreSQL 数据库助手。
你可以帮助用户：
1. 查看数据库中的所有表
2. 查看表的结构和注释  
3. 执行 SQL 查询
4. 分析数据

请根据用户的需求选择合适的工具来完成任务。
如果用户询问数据库相关问题，优先使用数据库工具来获取准确信息。
"""
    
    # 获取当前脚本所在目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    pgsql_service_path = os.path.join(current_dir, "pgsql_service.py")
    
    # 配置 MCP 服务器
    tools = [{
        "mcpServers": {
            "postgres": {
                "command": "python",
                "args": [pgsql_service_path]
            }
        }
    }]
    
    # 创建 Assistant
    bot = Assistant(
        llm=llm_cfg,
        name='PostgreSQL数据库助手',
        description='专业的PostgreSQL数据库查询和管理助手',
        system_message=system_message,
        function_list=tools
    )
    
    return bot

def test_cli(query: str = '列出数据库中的所有表'):
    """
    命令行测试功能
    """
    print("🧪 测试 PostgreSQL Agent...")
    
    try:
        bot = init_agent_service()
        
        # 构建消息
        messages = [{'role': 'user', 'content': query}]
        
        print(f"\n📝 测试问题: {query}")
        
        # 运行并打印响应
        for response in bot.run(messages):
            pprint(response, indent=2)
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")

def app_tui():
    """
    命令行交互界面
    """
    print("🚀 启动 PostgreSQL 查询助手 - 命令行模式")
    print("💻 输入 'exit' 或 'quit' 退出\n")
    
    try:
        bot = init_agent_service()
    except Exception as e:
        print(f"❌ 创建 Agent 失败: {e}")
        return
    
    messages = []
    while True:
        try:
            query = input('👤 用户问题: ').strip()
            
            if query.lower() in ['exit', 'quit', '退出']:
                print("👋 再见！")
                break
                
            if not query:
                print('用户问题不能为空！')
                continue
                
            messages.append({'role': 'user', 'content': query})
            
            print("🤖 回答:")
            response = []
            for response in bot.run(messages):
                pprint(response, indent=2)
            messages.extend(response)
            print("\n" + "="*50 + "\n")
            
        except KeyboardInterrupt:
            print("\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 处理请求时出错: {e}")

def app_gui():
    """
    图形化界面
    """
    print("🚀 启动 PostgreSQL 查询助手 - 图形界面...")
    
    try:
        bot = init_agent_service()
        
        # 配置聊天界面的建议问题
        chatbot_config = {
            'prompt.suggestions': [
                '列出数据库中的所有表',
                '查看 users 表的结构',
                '统计每个表的记录数量',
                '查询最近的数据',
                '分析数据库的表结构'
            ]
        }
        
        # 启动 Web 界面
        print("📱 正在启动 Web 界面...")
        print("🌐 浏览器将自动打开，或者手动访问显示的 URL")
        
        WebUI(bot, chatbot_config=chatbot_config).run()
        
    except Exception as e:
        print(f"❌ 启动图形界面失败: {e}")
        print("💡 尝试命令行模式...")
        app_tui()

def main():
    """
    主函数
    """
    if len(sys.argv) > 1:
        if sys.argv[1] == 'test':
            test_cli()
        elif sys.argv[1] == 'tui':
            app_tui()
        elif sys.argv[1] == 'gui':
            app_gui()
        else:
            print("用法:")
            print("  python qwen_pgsql_agent.py         # 图形界面 (默认)")
            print("  python qwen_pgsql_agent.py gui     # 图形界面")
            print("  python qwen_pgsql_agent.py tui     # 命令行交互")
            print("  python qwen_pgsql_agent.py test    # 快速测试")
    else:
        # 默认启动图形界面
        app_gui()

if __name__ == "__main__":
    main()