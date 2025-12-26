"""
命令行接口

提供elasticsearch-client命令行工具。
"""

import argparse
import asyncio
import sys
from typing import Dict, Any

from .client import ElasticsearchClient


def create_parser() -> argparse.ArgumentParser:
    """创建命令行参数解析器"""
    parser = argparse.ArgumentParser(
        description="Elasticsearch客户端增强工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--version", action="version", version="elasticsearch-client-enhancement 0.1.0"
    )

    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # 健康检查命令
    health_parser = subparsers.add_parser("health", help="检查Elasticsearch集群健康状态")
    health_parser.add_argument(
        "--host", default="localhost:9200", help="Elasticsearch主机地址"
    )

    # 索引列表命令
    list_parser = subparsers.add_parser("list-indices", help="列出所有索引")
    list_parser.add_argument(
        "--host", default="localhost:9200", help="Elasticsearch主机地址"
    )

    return parser


async def health_command(args) -> int:
    """执行健康检查命令"""
    config = {"elasticsearch": {"hosts": [f"http://{args.host}"]}}

    try:
        async with ElasticsearchClient(config) as client:
            health_status = await client.get_health_status()
            print(f"集群健康状态: {health_status['status']}")
            return 0
    except Exception as e:
        print(f"健康检查失败: {e}", file=sys.stderr)
        return 1


async def list_indices_command(args) -> int:
    """执行索引列表命令"""
    config = {"elasticsearch": {"hosts": [f"http://{args.host}"]}}

    try:
        async with ElasticsearchClient(config) as client:
            indices = await client.index_manager.list_indices()
            if indices:
                print("索引列表:")
                for index in indices:
                    print(f"  - {index['name']}")
            else:
                print("未找到索引")
            return 0
    except Exception as e:
        print(f"获取索引列表失败: {e}", file=sys.stderr)
        return 1


async def main_async() -> int:
    """异步主函数"""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    if args.command == "health":
        return await health_command(args)
    elif args.command == "list-indices":
        return await list_indices_command(args)
    else:
        print(f"未知命令: {args.command}", file=sys.stderr)
        return 1


def main() -> None:
    """主入口点"""
    try:
        exit_code = asyncio.run(main_async())
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n操作被用户中断", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"发生未预期的错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()