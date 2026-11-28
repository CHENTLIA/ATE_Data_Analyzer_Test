# 芯片测试数据自动化分析工具 (ATE Data Analyzer)

## 项目背景
本项目模拟半导体测试（ATE）场景，针对晶圆测试（CP）产生的大量 Die 数据进行自动化清洗、良率统计、参数过程能力（Cpk）分析，并自动生成文本测试报告，以替代人工手动处理 Excel 的低效流程。

## 技术栈
- Python, Pandas, Numpy
- Pytest (单元测试与冒烟测试)

## 核心功能
1. **数据清洗**：处理缺失值（NaN）和参数极端异常值（过滤 9999 等脏数据）。
2. **良率统计**：计算总体良率，并按 Wafer ID 分组统计各晶圆良率。
3. **过程能力分析**：计算关键参数（Param_1, Param_2）的 Cpk 和超限比例（Out of Spec）。
4. **自动化报告**：一键生成结构化的文本报告。

## 快速开始
1. 安装依赖：
   `pip install pandas numpy pytest`
2. 运行分析生成报告：
   `python src/report.py`
3. 运行单元测试：
   `python -m pytest -v`

## 测试覆盖
- 覆盖了 Cpk 计算的零标准差（std=0）与空数据边界。
- 覆盖了超限比例的 NaN 剔除逻辑。
- 覆盖了脏数据清洗后的报告生成冒烟测试。

### 🌟 最新更新 (Day 9-10)
- **数据可视化**：使用 `matplotlib` 生成各 Wafer 的良率柱状图，以及具体 Wafer 的 Die 坐标分布图（Wafer Map），直观呈现失效分布。
- **HTML 报告生成**：结合 Python 字符串模板与 CSS，一键生成图文并茂的 HTML 测试分析看板。
- **测试加固**：通过 `pytest` 覆盖了 HTML 模板注入与脏数据清洗的冒烟测试。