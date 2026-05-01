---
tags:
  - protocol
  - ufs
aliases:
  - Universal Flash Storage
  - UFS
  - eMMC
  - 手机存储
references:
  - 深入浅出SSD 第10章
confidence: 80
---

# UFS协议基础

## 摘要

UFS（Universal Flash Storage，通用闪存存储）是手机等移动设备的主流存储协议。它采用串行差分信号传输、全双工模式和命令队列机制，相比前辈 eMMC 在性能上有质的飞跃。UFS 由 JEDEC 组织制定标准。

## 详细内容

### 移动存储演进

```
SD卡 → eMMC → UFS（当前主流）
```

UFS v.s. eMMC 核心区别：
- **UFS**：串行差分信号、全双工、支持命令队列（异步处理）
- **eMMC**：并行信号、半双工、同步命令处理

### UFS 速度快的原因

1. **差分串行传输**：抗干扰能力强，可跑更高频率
2. **多通道支持**：目前最多双向各 2 个 Lane
3. **全双工**：读写可同时进行
4. **命令队列**：主机可同时发多条命令，设备乱序执行

### UFS 带宽演进

| 标准 | 单 Lane 速率 |
|------|-------------|
| UFS 2.0 | 5.8 Gb/s |
| UFS 3.0 | 11.6 Gb/s |
| UFS 4.0 | 23.2 Gb/s |

### 关键概念

**UPIU（UFS Protocol Information Unit）**：UFS 协议的基本数据单元，类似 NVMe 的命令和完成队列条目。

**RPMB（Replay Protected Memory Block）**：安全数据存储区域，用于存储密钥等敏感信息。

**低功耗设计**：UFS 针对移动设备深度优化功耗，支持多种电源状态切换。

### UFS 与 NVMe 的关系

UFS 是移动存储协议，NVMe 是 PC/企业级协议，两者目标场景不同：
- UFS：低功耗优先，适用于手机、平板等电池供电设备
- NVMe：高性能优先，适用于 PC、服务器等

## 相关页面

- [[NVMe协议基础]]
- [[SSD接口形态]]

## 待办 / 疑问

- UFS 4.0 vs NVMe 的性能和功耗对比
