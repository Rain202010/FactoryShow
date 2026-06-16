# 荣河工厂反应釜监控系统

基于 PySide6 构建的工厂反应釜实时监控桌面应用，支持模拟数据采集与 Modbus 硬件接入。

## 功能概览

- **总览页** — 按分组（1/2号五种料 / 3号七种料 / 4/5/6组三层）展示反应釜的实时重量、温度、物料和运行状态，包含动画工艺流程图和独立反应釜卡片
- **手动记录** — 一键保存当前反应釜采样数据至 SQLite 数据库，支持历史记录查看
- **趋势页** — 预留实时/历史曲线展示（当前显示占位说明）
- **配方/物料页** — 预留批次配方管理（当前显示占位说明）
- **设置页** — 预留系统配置入口（当前显示占位说明）

## 项目结构

```
FactoryProject/
├── run.py                          # 应用入口
├── requirements.txt                # Python 依赖
├── README.md
├── data/                           # 运行时数据（SQLite 数据库）
└── app/
    ├── main.py                     # 应用启动与初始化
    ├── config.py                   # 全局配置常量
    ├── models.py                   # 数据模型（dataclass）
    ├── acquisition/                # 数据采集层
    │   ├── base.py                 # 采集源抽象基类
    │   ├── simulator.py            # 模拟数据源（正弦波生成）
    │   └── modbus_client.py        # Modbus RTU/TCP 客户端
    ├── db/                         # 数据库层
    │   ├── database.py             # SQLite 数据库封装
    │   └── seed.py                 # 初始数据填充
    ├── engine/                     # 状态引擎
    │   └── state_engine.py         # 反应釜状态判定（稳定/加料/离线）
    └── ui/                         # 用户界面
        ├── main_window.py          # 主窗口（导航栏 + 页面切换）
        ├── overview.py             # 总览页
        ├── records_page.py         # 手动记录页
        ├── simple_pages.py         # 占位页面（趋势/配方/设置）
        ├── styles.py               # 全局 QSS 样式表
        └── widgets/
            ├── kettle_widget.py    # 反应釜卡片组件
            └── process_diagram.py  # 工艺流程图组件（自绘动画）
```

## 技术栈

| 组件       | 技术                        |
|-----------|----------------------------|
| GUI 框架  | PySide6 (Qt for Python)     |
| 数据库     | SQLite3                     |
| 采集协议   | Modbus RTU / TCP (pymodbus) |
| 串口通信   | pyserial                    |

## 快速开始

### 环境要求

- Python 3.10+
- pip

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行应用

```bash
python run.py
```

启动后将自动创建 `data/factory.db` 数据库文件并填充初始数据（6 个反应釜、12 种物料）。

### 切换到真实 Modbus 设备

默认使用模拟数据源。如需接入真实硬件，在 [app/main.py](app/main.py) 中将 `SimulatorSource()` 替换为 `ModbusSource`：

```python
from app.acquisition.modbus_client import ModbusConnectionConfig, ModbusPoint, ModbusSource

config = ModbusConnectionConfig(
    mode="rtu",              # "rtu" 或 "tcp"
    serial_port="/dev/tty.usbserial",
    baudrate=9600,
)
points = [
    ModbusPoint(
        kettle_code="RC-25-1",
        display_group="1/2 号五种料",
        weight_register=0,
        temperature_register=2,
        unit_id=1,
    ),
    # ... 其他点位
]
source = ModbusSource(config, points)
```

## 数据模型

### Kettle（反应釜）

用于描述一个反应釜的静态属性：编号、所属分组、组名、物料列表。

### KettleSample（采样点）

表示某一时刻的采集数据：反应釜编号、分组、重量(kg)、温度(°C)、物料编码、运行状态(filling/stable/offline)、通信状态。

### ManualRecord（手动记录）

用户手动保存的历史记录，写入 `manual_records` 表。

## 数据库表

| 表名              | 用途           |
|------------------|----------------|
| kettles          | 反应釜定义      |
| materials        | 物料定义        |
| manual_records   | 手动采样记录    |
| system_settings  | 系统配置键值对  |

## 状态判定逻辑

[app/engine/state_engine.py](app/engine/state_engine.py) 实现基于重量变化的状态判定：

- **offline** — 通信失败
- **filling** — 重量变化超过 0.2 kg 或模拟源标记为加料中
- **stable** — 重量无明显变化
# 反应釜监控系统

最终设计稿版本采用：

- Python
- PySide6 / Qt Quick / QML
- SQLite
- pymodbus

## 启动

```bash
./.venv/bin/python run.py
```

软件默认使用模拟数据源，打开后进入“1-5号反应釜”实时监控页面。

## 页面

- 1-5号反应釜实时监控
- 1-3号反应釜实时监控
- 趋势
- 记录
- 配方

## 验证

```bash
./.venv/bin/python -m unittest discover -s tests -v
QT_QPA_PLATFORM=offscreen ./.venv/bin/python tools/render_qml.py 0 artifacts/page-0.png
```

渲染检查支持页面编号：

- `0`：1-5号反应釜
- `1`：1-3号反应釜
- `2`：趋势
- `3`：记录
- `4`：配方

详细方案见 [08_最终版软件详细设计说明书.md](docs/08_最终版软件详细设计说明书.md)。
