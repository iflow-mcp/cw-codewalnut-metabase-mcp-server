import os
import sys
import logging

# 模拟 Metabase 环境变量
os.environ['METABASE_URL'] = 'http://localhost:3000'
os.environ['METABASE_API_KEY'] = 'mb_test_key_12345'
os.environ['TRANSPORT'] = 'stdio'

# 导入并运行主模块
import metabase_mcp_server

print("Testing import successful")
print(f"FastMCP instance: {metabase_mcp_server.mcp}")
# 尝试获取工具列表
print(f"MCP server type: {type(metabase_mcp_server.mcp)}")
