import pandas as pd
import numpy as np
from report import generate_html_report, generate_report

def test_generate_report_with_dirty_data(tmp_path):

    df = pd.DataFrame({
        'wafer': ['W01', 'W01', 'W02'],
        'bin': [1, np.nan, 1],
        'param_1': [1.0, 1.0, 1.0],
        'param_2': [3.3, 3.3, 3.4]
    })

    csv_path = tmp_path / 'dirty.csv'

    df.to_csv(csv_path, index=False)

    out_path = tmp_path/'dirty_report.txt'

    generate_report(csv_path, out_path)

    assert out_path.exists()
    content = out_path.read_text(encoding='utf-8')
    # 断言：清洗后，总测试数应该只有 2 行（丢掉了 bin 为 NaN 和 9999 的行）
    assert "总测试die数：2" in content

def test_generate_html_report(tmp_path):
    df = pd.DataFrame({
        'wafer': ['W01', 'W01', 'W02'],
        'bin': [1,1,2],
        'param_1': [1.0, 1.0, 1.0],
        'param_2': [3.3, 3.3, 3.3]
    })

    csv_path = tmp_path / 'dummy.csv'

    df.to_csv(csv_path, index=False)

    out_path = tmp_path / 'report.html'

    generate_html_report(csv_path, out_path, chart_dir=".")

    assert out_path.exists()

    content = out_path.read_text(encoding='utf-8')

    assert "<!DOCTYPE html>" in content
    assert "芯片测试数据分析报告 (ATE Report)" in content

    assert "总测试 Die 数：<span>3</span> 颗" in content

    assert "66.67%" in content