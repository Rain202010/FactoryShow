"""Modbus RTU/TCP 数据采集客户端。

通过 pymodbus 库读取仪表寄存器数据，支持多种数据类型解码
（uint16/int16/uint32/int32/float32）和字节序配置。
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import struct
from typing import Literal

from app.acquisition.base import AcquisitionSource
from app.models import KettleSample

# Modbus 寄存器数据类型
DataType = Literal["uint16", "int16", "uint32", "int32", "float32"]
# 双寄存器字序
WordOrder = Literal["big", "little"]


@dataclass(frozen=True)
class ModbusConnectionConfig:
    """Modbus 连接参数配置。

    Attributes:
        mode: 连接模式，"rtu" 串口或 "tcp" 网络。
        serial_port: 串口设备路径（rtu 模式）。
        baudrate: 波特率（rtu 模式）。
        bytesize: 数据位（rtu 模式）。
        parity: 校验位 N/E/O（rtu 模式）。
        stopbits: 停止位（rtu 模式）。
        host: 主机地址（tcp 模式）。
        tcp_port: 端口号（tcp 模式）。
        timeout: 通信超时（秒）。
    """
    mode: Literal["rtu", "tcp"]
    serial_port: str = "/dev/tty.usbserial"
    baudrate: int = 9600
    bytesize: int = 8
    parity: str = "N"
    stopbits: int = 1
    host: str = "127.0.0.1"
    tcp_port: int = 502
    timeout: float = 1.0


@dataclass(frozen=True)
class ModbusPoint:
    """单个 Modbus 采集点位定义。

    Attributes:
        kettle_code: 对应的反应釜编号。
        display_group: 所属 UI 显示分组。
        weight_register: 重量寄存器起始地址。
        temperature_register: 温度寄存器起始地址。
        unit_id: Modbus 从站地址。
        weight_scale: 重量缩放系数。
        temperature_scale: 温度缩放系数。
        weight_type: 重量寄存器数据类型。
        temperature_type: 温度寄存器数据类型。
        word_order: 双寄存器字序（big/little）。
        material_code: 物料编码（可选）。
    """
    kettle_code: str
    display_group: str
    weight_register: int
    temperature_register: int
    unit_id: int = 1
    weight_scale: float = 1.0
    temperature_scale: float = 1.0
    weight_type: DataType = "int32"
    temperature_type: DataType = "int16"
    word_order: WordOrder = "big"
    material_code: str = ""


class ModbusSource(AcquisitionSource):
    """通过 Modbus 协议读取仪表重量和温度数据。"""

    def __init__(self, config: ModbusConnectionConfig, points: list[ModbusPoint]):
        self.config = config
        self.points = points
        self.client = None

    def _connect(self):
        """建立 Modbus 连接（支持 RTU 串口和 TCP 网络两种模式）。"""
        if self.client and self.client.connected:
            return self.client

        if self.config.mode == "tcp":
            from pymodbus.client import ModbusTcpClient

            self.client = ModbusTcpClient(
                self.config.host,
                port=self.config.tcp_port,
                timeout=self.config.timeout,
            )
        else:
            from pymodbus.client import ModbusSerialClient

            self.client = ModbusSerialClient(
                self.config.serial_port,
                baudrate=self.config.baudrate,
                bytesize=self.config.bytesize,
                parity=self.config.parity,
                stopbits=self.config.stopbits,
                timeout=self.config.timeout,
            )

        self.client.connect()
        return self.client

    def read_samples(self) -> dict[str, KettleSample]:
        """读取所有配置点位的当前数据。

        Returns:
            dict[str, KettleSample]: 反应釜编号 -> 采样数据，通信失败时 comm_ok=False。
        """
        now = datetime.now()
        samples: dict[str, KettleSample] = {}
        client = self._connect()

        for point in self.points:
            # 读取重量寄存器
            weight = self._read_scaled_value(
                client,
                point.weight_register,
                point.unit_id,
                point.weight_type,
                point.weight_scale,
                point.word_order,
            )
            # 读取温度寄存器
            temperature = self._read_scaled_value(
                client,
                point.temperature_register,
                point.unit_id,
                point.temperature_type,
                point.temperature_scale,
                point.word_order,
            )
            comm_ok = weight is not None and temperature is not None
            samples[point.kettle_code] = KettleSample(
                kettle_code=point.kettle_code,
                display_group=point.display_group,
                weight=round(weight or 0.0, 2),
                temperature=round(temperature or 0.0, 2),
                material_code=point.material_code,
                status="stable" if comm_ok else "offline",
                comm_ok=comm_ok,
                sampled_at=now,
            )
        return samples

    def close(self) -> None:
        """关闭 Modbus 连接。"""
        if self.client:
            self.client.close()

    def _read_scaled_value(
        self,
        client,
        register: int,
        unit_id: int,
        data_type: DataType,
        scale: float,
        word_order: WordOrder,
    ) -> float | None:
        """读取单个寄存器地址并解码为浮点数。

        Args:
            client: pymodbus 客户端实例。
            register: 寄存器起始地址。
            unit_id: 从站 ID。
            data_type: 数据类型。
            scale: 缩放系数。
            word_order: 多寄存器字序。

        Returns:
            解码后的数值，通信失败返回 None。
        """
        # 单寄存器（16位）或双寄存器（32位）
        count = 1 if data_type in ("uint16", "int16") else 2
        try:
            response = client.read_holding_registers(register, count=count, device_id=unit_id)
        except Exception:
            return None

        if response is None or response.isError() or not hasattr(response, "registers"):
            return None
        registers = response.registers
        if len(registers) < count:
            return None
        return self._decode_registers(registers[:count], data_type, word_order) * scale

    @staticmethod
    def _decode_registers(registers: list[int], data_type: DataType, word_order: WordOrder) -> float:
        """将 Modbus 寄存器原始值解码为 Python 浮点数。"""
        if data_type == "uint16":
            return float(registers[0])
        if data_type == "int16":
            # 有符号 16 位补码转换
            value = registers[0]
            return float(value - 0x10000 if value & 0x8000 else value)

        # 双寄存器按字序组合为 32 位原始值
        words = registers if word_order == "big" else list(reversed(registers))
        raw = (words[0] << 16) | words[1]
        if data_type == "uint32":
            return float(raw)
        if data_type == "int32":
            # 有符号 32 位补码转换
            return float(raw - 0x100000000 if raw & 0x80000000 else raw)
        if data_type == "float32":
            # IEEE 754 单精度浮点
            return float(struct.unpack(">f", struct.pack(">HH", words[0], words[1]))[0])

        raise ValueError(f"Unsupported Modbus data type: {data_type}")
