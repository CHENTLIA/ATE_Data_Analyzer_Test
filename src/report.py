import pandas as pd

from process import yield_by_wafer

from stats import cpk, out_of_spec_ratio

from pathlib import Path


def generate_report(input_csv, output_text):

    df = pd.read_csv(input_csv)

    # 过滤 bin 为 NaN 的行
    df = df.dropna(subset=['bin'])

    # 过滤 param_2 大于 10 的行
    if 'param_2' in df.columns:
        df = df[df['param_2'] < 10]

    total_dies = len(df)

    overall_yield = (df['bin'] ==1).mean()

    wafer_yields = yield_by_wafer(df)


    lines = []

    lines.append('===  芯片测试报告 ===')

    lines.append(f"总测试die数：{total_dies}")

    lines.append(f"总体良率：{overall_yield:.2%}")

    lines.append('\n---各wafer良率---')

    for wafer, y in wafer_yields.items():
        lines.append(f"{wafer}：{y:.2%}")

    specs = {'param_1': (0.9, 1.1), 'param_2': (3.0, 3.6)}

    lines.append("\n---参数规格---")

    for col, (lsl, usl) in specs.items():
        c = cpk(df[col], lsl, usl)

        oos = out_of_spec_ratio(df[col], lsl, usl)

        if c is None:
            lines.append(f"{col}：Cpk=N/A，超限比例={oos:.2%}")
        else:
            lines.append(f"{col}：Cpk={c:.2f}，超限比例={oos:.2%}")

    with open(output_text, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


def generate_html_report(input_csv, output_html, chart_dir="."):
    # 生成html报告
    df = pd.read_csv(input_csv)
    df = df.dropna(subset=['bin'])
    if 'param_2' in df.columns:
        df = df[df['param_2'] < 10.0]

    total_dies = len(df)

    overall_yield = (df['bin'] ==1).mean()

    wafer_yields = yield_by_wafer(df)


    table_rows = ''

    for wafer, y in wafer_yields.items():
        table_rows += f"<tr><td>{wafer}</td><td>{y:.2%}</td></tr>"


    html_content = f"""
        <!DOCTYPE html>
        <html>
        <meta charset="utf-8">
        <title>芯片测试数据分析报告</title>
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 40px; background-color: #f4f7f6; color: #333; }}
            h1 {{ color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }}
            h2 {{ color: #2980b9; margin-top: 30px; }}
            .card {{ background: white; padding: 25px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); margin-bottom: 30px; }}
            .summary {{ font-size: 1.2em; }}
            .summary span {{ font-weight: bold; color: #e74c3c; }}
            table {{ border-collapse: collapse; width: 50%; margin-top: 10px; }}
            th, td {{ border: 1px solid #ddd; padding: 10px; text-align: center; }}
            th {{ background-color: #3498db; color: white; }}
            img {{ max-width: 100%; height: auto; border: 1px solid #eee; border-radius: 5px; margin-top: 10px; }}
        </style>
    </head>
    <body>
        <h1>芯片测试数据分析报告 (ATE Report)</h1>
        
        <div class="card summary">
            <h2>一、总体概况</h2>
            <p>总测试 Die 数：<span>{total_dies}</span> 颗</p>
            <p>总体良率：<span>{overall_yield:.2%}</span></p>
        </div>

        <div class="card">
            <h2>二、各 Wafer 良率统计</h2>
            <img src="{chart_dir}/yield_chart.png" alt="良率柱状图">
            <table>
                <tr><th>Wafer ID</th><th>Yield (良率)</th></tr>
                {table_rows}
            </table>
        </div>

        <div class="card">
            <h2>三、Wafer Map 分布 (以 W01 为例)</h2>
            <p>绿色方块为 Pass (Bin=1)，红色方块为 Fail (Bin!=1)</p>
            <img src="{chart_dir}/wafer_map_W01.png" alt="Wafer Map">
        </div>
        </body>
        </html>
    """

    with open(output_html, 'w', encoding='utf-8') as f:
        f.write(html_content)



if __name__ == '__main__':

    current_dir = Path(__file__).resolve().parent

    data_dir = current_dir.parent / 'data'

    csv_path = data_dir / 'die_test_data.csv'

    generate_report(csv_path, data_dir / 'report.txt')

    generate_html_report(csv_path, data_dir / 'report.html', chart_dir=".")


    print("报告生成完成")