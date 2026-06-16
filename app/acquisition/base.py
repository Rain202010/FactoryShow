"""采集源抽象基类。

所有数据采集源（模拟、Modbus 等）必须实现此接口，
保证上层调度器能以统一方式获取采样数据。
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.models import KettleSample


class AcquisitionSource(ABC):
    """采集源抽象基类。

    子类需实现 read_samples() 方法，返回以反应釜编号为键的采样数据字典。
    """

    @abstractmethod
    def read_samples(self) -> dict[str, KettleSample]:
        """读取所有反应釜的最新采样数据。

        Returns:
            dict: 键为反应釜编号（如 RC-25-1），值为 KettleSample 实例。
        """
