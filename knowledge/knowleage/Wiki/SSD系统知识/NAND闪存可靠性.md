---
tags:
  - nand
  - firmware
aliases:
  - RBER
  - Read Disturb
  - 读干扰
  - Data Retention
  - P/E Cycle
  - 数据保持
references:
  - 深入浅出SSD 第5章
confidence: 85
---

# NAND闪存可靠性

## 摘要

NAND 闪存是一种不可靠介质，天然存在数据位翻转问题。导致数据错误的主要因素包括擦写磨损（P/E Cycle）、读取干扰（Read Disturb）、编程干扰（Program Disturb）和数据保持（Data Retention）问题。SSD 通过 ECC 纠错、FTL 管理和数据刷新等机制确保数据完整性。

## 详细内容

### 数据错误的根本原因

**1. 擦写磨损（P/E Cycle）**
每次擦写操作都会对隧道氧化层造成物理损伤。随着擦写次数增加，氧化层的绝缘效果变差，电子进出浮栅变得不可控，最终导致存储单元失效。

**2. 读取干扰（Read Disturb）**
读操作虽不会损伤氧化层，但反复读取同一页会使其周围页的电荷分布受到影响。每页可读次数有限，超过阈值后数据可能出错。FTL 需要监控读次数并在达到阈值前搬走数据。

**3. 编程干扰（Program Disturb）**
写入一个页时的高电压会影响同一块内其他页的电荷状态。

**4. 数据保持（Data Retention）**
浮栅中的电子会随时间缓慢泄漏（"天下没有不透风的墙"），导致存储的 0 变成 1。P/E 次数越多，泄漏越快。高温会加速电荷泄漏。

### 关键指标

**RBER（Raw Bit Error Rate）**
- 闪存介质的原始错误比特率
- 随 P/E Cycle 增加而升高
- 企业级闪存和消费级闪存的 RBER 不同
- 同一块内慢页（Upper Page）的 RBER 比快页（Lower Page）高 2 个数量级

**UBER（Uncorrectable Bit Error Rate）**
经 ECC 纠错后仍不可修复的错误概率。参见 [[ECC纠错码]]。

### SSD 的应对手段

| 问题 | 应对手段 |
|------|---------|
| 擦写磨损 | 磨损均衡 ([[FTL核心技术]]) |
| 读取干扰 | 读次数监控 + 数据搬迁 ([[FTL核心技术]]) |
| 数据保持 | 上电后扫描 + 数据刷新 ([[FTL核心技术]]) |
| 位翻转 | ECC/LDPC 纠错 ([[ECC纠错码]]) |
| 坏块 | 坏块管理 ([[FTL核心技术]]) |

## 相关页面

- [[NAND闪存基本原理]]
- [[FTL核心技术]]
- [[ECC纠错码]]

## 待办 / 疑问

- 补充不同 3D NAND 厂商（YMTC、Kioxia、Samsung）的可靠性特性对比
