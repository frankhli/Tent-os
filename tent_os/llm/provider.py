"""LLM Provider 抽象接口 —— 参考 OpenClaw provider 设计

支持 provider/model 格式，如:
    - kimi_coding/kimi-k2.6
    - openai/gpt-4o
    - anthropic/claude-3-opus

每个 provider 实现统一的 chat/chat_stream/generate_plan 接口。
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Callable


class LLMProvider(ABC):
    """LLM Provider 抽象基类"""
    
    @abstractmethod
    async def chat(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """非流式对话"""
        pass
    
    @abstractmethod
    async def chat_stream(
        self, 
        messages: List[Dict[str, str]], 
        on_chunk: Callable[[str], None],
        **kwargs
    ) -> str:
        """流式对话
        
        Args:
            messages: [{role, content}, ...]
            on_chunk: 每收到一个 text chunk 调用一次
        
        Returns:
            完整响应文本
        """
        pass
    
    @abstractmethod
    async def generate_plan(self, task: str, tools: List[Dict], extra_context: str = "") -> Dict:
        """生成任务执行方案（返回 JSON Plan）"""
        pass
    
    @property
    @abstractmethod
    def model_id(self) -> str:
        """provider/model 格式的模型 ID"""
        pass
