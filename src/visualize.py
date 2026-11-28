import pandas as pd

import matplotlib.pyplot as plt

import sys

import os

# 为了让 visualize.py 能够独立运行，需要添加以下代码

sys.path.append(os.path.dirname(__file__))

from process import yield_by_wafer


# 绘制各晶圆(Wafer)良率统计柱状图

def plot_wafer_map(df, wafer_id, output_dir="../data"):
    w_df = df[df['wafer'] == wafer_id]

    plt.rcParams['font.sans-serif'] = ['SimHei']
    plt.rcParams['axes.unicode_minus'] = False
    

    # 区分pass 和 fail
    pass_df = w_df[w_df['bin'] == 1]

    fail_df = w_df[w_df['bin'] != 1]

    # 建图
    fig, ax = plt.subplots(figsize=(8, 8))

    ax.scatter(pass_df['x'], pass_df['y'], c='#2ecc71', marker='s', s=200, edgecolors='white', linewidth=1, label='Pass (bin=1)')

    ax.scatter(fail_df['x'], fail_df['y'], c='#e74c3c', marker='s', s=200, edgecolors='white', linewidth=1, label='Fail (bin!=1)')


    ax.set_title(f'晶圆地图-{wafer_id}', fontsize=16)

    ax.set_xlabel('Die X')
    ax.set_ylabel('Die Y')


    ax.set_aspect('equal')

    ax.set_xticks(range(int(w_df['x'].min()), int(w_df['x'].max()) + 1))

    ax.set_yticks(range(int(w_df['y'].min()), int(w_df['y'].max()) + 1))


    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.spines['left'].set_visible(False)

    ax.tick_params(axis='both', which='both', length=0)

    ax.legend(loc='upper right')


    plt.tight_layout()

    img_path = f"{output_dir}/wafer_map_{wafer_id}.png"

    plt.savefig(img_path)
    print(f"已保存图片到 {img_path}")
    # plt.close()



def plot_wafer_yield(df, output_dir="../data"):
    yields = yield_by_wafer(df) * 100

    # 设置中文字体
    plt.rcParams['font.sans-serif'] = ['SimHei']
    plt.rcParams['axes.unicode_minus'] = False

    # 画图
    fig, ax = plt.subplots(figsize=(8, 5))

    bars = ax.bar(yields.index, yields.values, color='skyblue', edgecolor='black')

    ax.set_title('各晶圆(Wafer)良率统计')
    ax.set_ylabel('良率(%)')
    ax.set_ylim(0, 100)

    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, yval, f'{yval:.2f}%', ha='center', va='bottom')


    plt.tight_layout()

    img_path = os.path.join(output_dir, 'wafer_yield.png')

    plt.savefig(img_path)

    print(f"已保存图片到 {img_path}")


if __name__ == "__main__":
    df = pd.read_csv('../data/die_test_data.csv')

    # plot_wafer_yield(df)
    plot_wafer_map(df, 'W01')
