import pandas as pd

from process import yield_by_wafer

from stats import cpk, out_of_spec_ratio


def generate_report(input_csv, output_txt):
    df = pd.read_csv(input_csv)

    # 数据清洗
    df = df.dropna(subset=['bin'])

    if 'param_2' in df.columns:
        df = df[df['param_2'] < 10.0]


    total_dies = len(df)

    overall_yield = (df['bin'] == 1).mean()

    wafer_yield = yield_by_wafer(df)

    # 计算参数指标
    specs = {
        'param_1': (0.9, 1.1),
        'param_2': (3.0, 3.6)
    }

    lines = []

    lines.append("芯片测试报告")
    lines.append(f"总测试die数：{total_dies}")
    lines.append(f"总体良率: {overall_yield:.2%}")


    lines.append("\n---各wafer良率---")
    for wafer, y in wafer_yield.items():
        lines.append(f"{wafer}: {y:.2%}")

    lines.append("\n---参数指标---")

    for col, (lsl, usl) in specs.items():
        c = cpk(df[col], lsl, usl)
        oos = out_of_spec_ratio(df[col], lsl, usl)
        # lines.append(f"{col}: Cpk={c:.2f}, 超限比例={oos:.2%}")
        if c is None:
            lines.append(f"{col}: Cpk=N/A, 超限比例={oos:.2%}")
        else:
            lines.append(f"{col}: Cpk={c:.2f}, 超限比例={oos:.2%}")

    with open(output_txt, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


if __name__ == '__main__':
    # generate_report('data/die_test_data.csv', 'report.txt')
    # print('报告已生成: report.txt')

    try:
        generate_report('data/dirty_data.csv', 'dirty_report.txt')
        print('跑通了')

    except Exception as e:
        print(f'跑通失败: {e}')