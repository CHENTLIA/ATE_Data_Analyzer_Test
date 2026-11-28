import pandas as pd
import numpy as np
from report import generate_report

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