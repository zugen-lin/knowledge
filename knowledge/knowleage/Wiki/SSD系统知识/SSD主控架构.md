---
tags:
  - ssd
  - firmware
  - hardware
aliases:
  - SSD控制器
  - 主控
  - Controller
references:
  - 深入浅出SSD 第4章
confidence: 85
---

# SSD主控架构

## 摘要

SSD 主控（Controller）是一个片上系统（SoC），负责处理来自主机的命令并管理闪存颗粒。主控架构主要包含前端主机接口、后端闪存接口、数据处理单元、内存子系统、安全子系统和 CPU 计算子系统。

## 详细内容

### 主控核心模块

**1. PCIe/NVMe 前端子系统**
负责处理来自主机的命令。PCIe 决定前端带宽：
- 消费级主流：4 Lane
- 企业级：8 Lane 或更多
- PCIe PHY 核心 IP 供应商：Synopsys、Cadence、Rambus

主机通过 SQ（提交队列）提交命令 → Doorbell 通知控制器 → 控制器取命令执行 → CQ（完成队列）返回结果。

**2. NAND 闪存控制器后端子系统**
包括任务调度器、数据处理单元和闪存驱动：
- **写方向**：固件元数据 + 用户数据 → RAID 引擎异或 → 扰码器伪随机化 → LDPC 编码
- **读方向**：LDPC 译码 → 扰码器去随机化 → 去除固件元数据

**3. 内存子系统**
- **片上 SRAM**：按 AU（Allocation Unit，通常 4KB）管理，速度极快
- **外置 DRAM**：存放 L2P 映射表和用户写数据，通过 DRAM 控制器访问
- **DRAM-less 方案**：消费级 SSD 为降成本可选无 DRAM 方案

**4. 安全子系统**
- 固件签名与验签：SHA-256/SM3、RSA/SM2
- 用户数据加密：AES-XTS-256/128、SM4-XTS-128
- TCG Opal 自加密盘标准

**5. CPU 计算子系统**
- 主流 CPU 核：ARM R 系列（R5/R8）、Synopsys ARC、RISC-V
- 高端企业级：ARM A 系列（A53/A55）
- 多核间通过共享 TCM 或专用硬件实现通信

### 主控厂商格局

老牌厂商洗牌，国内主控创业公司不断涌现（联芸、英韧、大普微等），SSD/UFS 主控及固件开发人才在国内开始发力。

## 相关页面

- [[SSD概述与工作原理]]
- [[FTL核心技术]]
- [[NVMe协议基础]]
- [[PCIe协议基础]]
- [[NAND闪存基本原理]]

## 待办 / 疑问

- 补充 RISC-V 在 SSD 主控中的应用趋势
