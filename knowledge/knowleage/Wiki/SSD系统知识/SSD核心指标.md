---
tags:
  - ssd
  - firmware
  - test
aliases:
  - IOPS
  - 吞吐量
  - DWPD
  - TBW
  - UBER
references:
  - 深入浅出SSD 第1.5节
confidence: 90
---

# SSD核心指标

## 摘要

评估一款 SSD 需要从性能、寿命和可靠性三个维度综合衡量。性能指标包括 IOPS、吞吐量和延时；寿命指标包括 DWPD 和 TBW；可靠性指标包括 UBER、RBER 和 MTBF。

## 详细内容

### 性能指标

**IOPS**（Input/Output Per Second）：每秒完成的 I/O 请求数，通常针对 4KB 小数据块随机读写，越大越好。

**吞吐量**（Throughput/Bandwidth）：每秒读写的数据传输量，通常针对大块数据（如 512KB）顺序读写，以 MB/s 为单位。

**延时**（Latency）：
- 平均延时（Average Latency）：所有命令响应时间的平均值
- 最大延时（Max Latency）：测试周期内最长的响应时间，直接影响用户体验
- 服务质量（QoS）：以 99%~99.999% 百分位衡量延时分布

**访问模式**：性能测试需考虑三个维度组合：随机/顺序（Random/Sequential）、块大小（Block Size：4KB~512KB）、读写比（Read/Write Ratio）

### 寿命指标

**DWPD**（Drive Writes Per Day）：在保质期内，用户每天可把盘写满的次数。消费级通常约 0.3 DWPD，企业级写密集型可达 10 DWPD 以上。

**TBW**（Terabytes Written）：生命周期内可写入的总字节数。计算公式：

$$TBW = \frac{NAND PE Cycles \times Capacity}{WA}$$

其中 **WA**（Write Amplification，写放大）是核心影响因素。

### 可靠性指标

**RBER**（Raw Bit Error Rate）：闪存介质的原始错误比特率，反映闪存质量，随 P/E Cycle 增加而升高。

**UBER**（Uncorrectable Bit Error Rate）：经 ECC 纠错后仍残留的不可修复错误概率。企业级需求通常比消费级严格 10 倍。

**MTBF**（Mean Time Between Failure）：平均故障间隔时间，反映产品整体可靠性。

## 相关页面

- [[SSD概述与工作原理]]
- [[ECC纠错码]]
- [[FTL核心技术]]
- [[SSD测试方法]]

## 待办 / 疑问

- 不同闪存介质（TLC vs QLC）的 RBER 典型值范围
