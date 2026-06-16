"""数据采集包。

提供采集源抽象基类及两种实现：
- SimulatorSource：基于正弦波的模拟数据源，用于开发调试
- ModbusSource：通过 Modbus RTU/TCP 协议读取真实硬件数据
"""
