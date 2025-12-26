"""
重试机制工具

提供重试策略和指数退避算法。
"""

import asyncio
import random
from dataclasses import dataclass
from typing import Any, Callable, List


@dataclass
class RetryPolicy:
    """重试策略配置"""

    max_attempts: int = 3
    backoff_factor: float = 2.0
    max_backoff: float = 60.0
    retry_on_errors: List[str] = None  # 错误代码列表

    def __post_init__(self):
        if self.retry_on_errors is None:
            self.retry_on_errors = []

    def should_retry(self, error_code: str, attempt: int) -> bool:
        """
        判断是否应该重试

        Args:
            error_code: 错误代码
            attempt: 当前尝试次数

        Returns:
            bool: 是否应该重试
        """
        if attempt >= self.max_attempts:
            return False

        if self.retry_on_errors and error_code not in self.retry_on_errors:
            return False

        return True

    def get_backoff_delay(self, attempt: int) -> float:
        """
        计算退避延迟时间

        Args:
            attempt: 尝试次数

        Returns:
            float: 延迟时间（秒）
        """
        delay = min(self.backoff_factor**attempt, self.max_backoff)

        # 添加随机抖动
        jitter = delay * 0.1 * random.random()
        return delay + jitter


async def exponential_backoff(
    func: Callable, policy: RetryPolicy, *args, **kwargs
) -> Any:
    """
    使用指数退避策略执行函数

    Args:
        func: 要执行的函数
        policy: 重试策略
        *args: 函数参数
        **kwargs: 函数关键字参数

    Returns:
        Any: 函数执行结果

    Raises:
        Exception: 重试次数耗尽后的最后一个异常
    """
    last_exception = None

    for attempt in range(policy.max_attempts):
        try:
            if asyncio.iscoroutinefunction(func):
                return await func(*args, **kwargs)
            else:
                return func(*args, **kwargs)
        except Exception as e:
            last_exception = e
            error_code = getattr(e, "code", str(type(e).__name__))

            if not policy.should_retry(error_code, attempt + 1):
                break

            if attempt < policy.max_attempts - 1:
                delay = policy.get_backoff_delay(attempt)
                await asyncio.sleep(delay)

    raise last_exception
