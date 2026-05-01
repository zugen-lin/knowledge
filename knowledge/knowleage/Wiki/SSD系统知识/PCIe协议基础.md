---
tags:
  - protocol
  - hardware
aliases:
  - PCI Express
  - PCIe
  - TLP
  - 拓扑
references:
  - 深入浅出SSD 第8章
confidence: 85
---

# PCIe协议基础

## 摘要

PCIe（Peripheral Component Interconnect Express）是一种高速串行总线标准，是当前 NVMe SSD 的主流物理接口。PCIe 采用串行差分信号传输、双单工（Dual-Simplex）工作模式，通过 Lane 数量扩展带宽，以 TLP（事务层包）形式传输数据。

## 详细内容

### PCIe 速度演进

| 代际 | 传输速率 | 编码 | x1 带宽（双向） |
|------|---------|------|----------------|
| PCIe 1.0 | 2.5 GT/s | 8/10b | 0.5 GB/s |
| PCIe 2.0 | 5.0 GT/s | 8/10b | 1.0 GB/s |
| PCIe 3.0 | 8.0 GT/s | 128/130b | ~2.0 GB/s |
| PCIe 4.0 | 16 GT/s | 128/130b | ~4.0 GB/s |
| PCIe 5.0 | 32 GT/s | 128/130b | ~8.0 GB/s |
| PCIe 6.0 | 64 GT/s | 242b PAM4 | ~16.0 GB/s |

### 与 SATA 的区别

- **SATA**：半双工，同一时间只能读或写，协议开销大
- **PCIe**：双单工（近似全双工），可同时读写；Lane 数可扩展（x1/x4/x8/x16/x32）

### 拓扑结构

PCIe 采用**树形拓扑**，由 Root Complex（根复合体）连接终端设备（Endpoint）和 Switch（交换机）。与 PCI 总线型拓扑不同，PCIe 使用点对点连接，不需要总线仲裁。

### 分层结构

PCIe 协议栈由三层组成：
1. **事务层（Transaction Layer）**：生成和接收 TLP（事务层包），处理读写请求、完成包等
2. **数据链路层（Data Link Layer）**：确保链路可靠性，错误检测和重传
3. **物理层（Physical Layer）**：处理实际的电气信号传输、编码、链路训练

### TLP 类型

- **MRd/MWr**：内存读/写请求
- **Cpl/CplD**：完成包（不带数据/带数据）
- **Msg**：消息（中断等）

### 配置与地址空间

PCIe 支持三种地址空间：
- **内存空间**：主要数据传输使用
- **IO 空间**：遗留设备支持
- **配置空间**：设备枚举和配置（标准 256B + 扩展）

## 相关页面

- [[NVMe协议基础]]
- [[SSD接口形态]]

## 待办 / 疑问

- PCIe 6.0 PAM4 编码对 SSD 设计的潜在影响
