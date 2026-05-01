---
tags:
  - protocol
  - firmware
aliases:
  - NVMe
  - NVM Express
  - 队列
  - Submission Queue
  - Completion Queue
references:
  - 深入浅出SSD 第9章
confidence: 85
---

# NVMe协议基础

## 摘要

NVMe（Non-Volatile Memory Express）是专为 SSD 设计的高性能协议，运行在 PCIe 接口之上。相比传统 AHCI 协议，NVMe 通过多队列、低延迟中断、精简寄存器访问等方式，释放了 PCIe SSD 的性能潜力。

## 详细内容

### 从 AHCI 到 NVMe

AHCI（Advanced Host Controller Interface）是为 HDD 设计的协议：
- 单队列，最大队列深度 32
- 已无法满足高性能 SSD 需求

NVMe 的诞生（2009 年由 Intel、Dell、Samsung、Marvell 等制定）：
- 最大队列数：64K 个
- 最大队列深度：64K（每个队列）
- 相比 AHCI，NVMe 延迟更低、IOPS 更高、功耗更低

### 核心架构

NVMe 使用**提交队列（SQ）和完成队列（CQ）** 的机制：
1. 主机向 SQ 提交命令
2. 主机写 Doorbell 寄存器通知 SSD
3. SSD 从 SQ 取出命令并执行
4. 执行完成后写入 CQ
5. SSD 发送中断（MSI-X）通知主机
6. 主机处理 CQ 条目并释放资源

### NVMe vs AHCI 优势

| 对比项 | AHCI | NVMe |
|--------|------|------|
| 队列数 | 1 | 64K |
| 队列深度 | 32 | 64K |
| 中断 | 引脚中断 | MSI-X（每个核独立） |
| 寄存器访问 | 串行化 | 精简 |
| 多核并发 | 需锁同步 | 核间无锁设计 |

### 命令集

- **Admin 命令**：设备管理、命名空间管理、固件下载等
- **IO 命令**：读、写、数据保护等
- 扩展命令集：KV 命令集、ZNS 命令集等

### NVMe over Fabrics (NVMe-oF)

将 NVMe 扩展到网络层面，支持 NVMe/TCP、NVMe/RDMA（RoCE、InfiniBand）等传输方式，实现分布式存储架构。

### 主要特性

- **命名空间（Namespace）**：逻辑上独立的存储空间
- **端到端数据保护（PI）**：DIX/DIF 支持
- **电源管理**：自动功耗状态切换、动态能耗管理
- **主机内存缓冲（HMB）**：DRAM-less SSD 借用主机内存提升性能

## 相关页面

- [[PCIe协议基础]]
- [[SSD主控架构]]
- [[UFS协议基础]]

## 待办 / 疑问

- NVMe 2.0 相比 1.4 的关键变化整理
