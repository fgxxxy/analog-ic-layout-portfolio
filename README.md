# 模拟 IC 版图与验证作品集

[打开作品集网页](https://fgxxxy.github.io/analog-ic-layout-portfolio/)

两项 SMIC 180 nm 版图实践，展示从 **Cadence Virtuoso** 版图实现到 **Calibre DRC/LVS**，再到提取网表仿真与问题分析的过程。原工程使用商业工艺环境。本仓库公开项目复盘、汇总测量数据、独立绘制的示意图，以及可在任意环境运行的教学代码。

| 项目 | 工作与结果 |
| --- | --- |
| [运算放大器版图与寄生后仿真](https://fgxxxy.github.io/analog-ic-layout-portfolio/#opamp) | M2 线尾整理，保留过孔与有效连接。裁短 14 条 M2 线段的 23 个端头，减少 108.55 µm 线长。Calibre DRC 404 项检查 0 违规，匹配的 LVS 配置结果一致。使用 xRC 与 Spectre STB 比较整理前后的环路响应。 |
| [多支路电流下拉源（Current Sink）](https://fgxxxy.github.io/analog-ic-layout-portfolio/#current-sink) | 根据给定原理图实现级联 NMOS 电流镜版图。DRC 404 项检查 0 违规，LVS 匹配 6 个端口及 17 条归约后网络。在标称条件下通过提取的器件网表核对支路电流，追溯公共输出端的并流。 |

![过孔后的冗余 M2 线尾整理原理示意](assets/opamp-trim.svg)

## 运行教学示例

需要 Python 3.10 或更高版本，无第三方依赖。所有坐标均为示例单位。程序根据受保护的接点区间和给定保留量，计算可以裁去的左右线尾。示例只处理一维区间，未实现工艺 DRC、网表比较或寄生提取。

```sh
python -m examples.trim_wire
python -m unittest discover -s tests -v
```

公开的项目汇总数据见 [`data/measurements.json`](data/measurements.json)。相关测试条件、版本差异和结果边界见作品集网页。

## 公开范围与许可证

仓库内新写的文档、示意图和教学代码采用 [MIT 许可证](LICENSE)。公开汇总结果用于交流版图实现与验证流程。商业 PDK、模型、工艺规则、GDS、提取网表、仿真原始输出和课程原理图均未包含。本仓库不提供原工程的完整复跑环境。
