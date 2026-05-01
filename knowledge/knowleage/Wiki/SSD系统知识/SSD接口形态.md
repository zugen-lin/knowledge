---
tags:
  - ssd
  - hardware
aliases:
  - Form Factor
  - M.2
  - U.2
  - EDSFF
  - BGA SSD
references:
  - 深入浅出SSD 第1.6节
confidence: 85
---

# SSD接口形态

## 摘要

SSD 作为标准件，需遵循不同应用场景下的接口形态（Form Factor）规范。主流形态包括 2.5in、M.2、U.2、EDSFF 和 BGA SSD，各有不同的尺寸、接口和适用场景。

## 详细内容

### 主流形态一览

| 形态 | 尺寸 | 接口协议 | 典型场景 |
|------|------|---------|---------|
| 2.5in | 100×70×7mm | SATA/SAS/PCIe | 企业级、台式机 |
| M.2 | 22×42/60/80/110mm | SATA/PCIe x2/x4 | 消费级笔记本 |
| mSATA | 51×30mm | SATA | 老款笔记本（已淘汰） |
| U.2 (SFF-8639) | 2.5in | PCIe/SAS/SATA | 企业级 |
| EDSFF (E1/E3) | 细长条形 | PCIe | 数据中心 1U/2U |
| BGA SSD | 16×20mm | PCIe | 平板、超薄设备 |

### M.2 详解

M.2（原 NGFF）是目前消费级市场的主流形态，宽度固定 22mm，长度从 42mm 到 110mm（如 2242、2260、2280、22110）。

Key ID：
- **B key**（Socket 2）：支持 SATA / PCIe x2，最大带宽约 2GB/s
- **M key**（Socket 3）：支持 PCIe x4，最大带宽可达 4GB/s+

### U.2 (SFF-8639)

U.2 的设计目标是统一 SAS、SATA、PCIe 三种接口，方便企业用户部署。

### EDSFF

专为数据中心设计的新型规格。相比 U.2 和 M.2，EDSFF 在 1U/2U 服务器中提供更优的空间利用率、散热和信号完整性。

### BGA SSD

半导体高度集成的产物，将主控和闪存封装在一个 BGA 封装中。三星 PM971 是首款量产的消费级 BGA SSD。

## 相关页面

- [[SSD概述与工作原理]]
- [[PCIe协议基础]]

## 待办 / 疑问

- 
