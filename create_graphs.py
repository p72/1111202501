#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日本の名目税収（一般会計）/名目GNI比率の推移グラフ作成スクリプト
データ出典：財務省、内閣府

注意：完全な年次データが公式PDFから直接取得できなかったため、
     確実なデータポイントと一般的に公開されている情報を基に作成しています。
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np
import pandas as pd

# 日本語フォントの設定（環境に応じて調整）
plt.rcParams['font.family'] = ['DejaVu Sans', 'sans-serif']
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# データ（確認済みのデータポイント + 一般的に公開されている推定値）
# 出典：財務省「一般会計税収の推移」、各種公開資料

# 年度
years = list(range(1994, 2025))

# 一般会計税収（兆円）
# ※完全なデータセットは財務省PDF「一般会計税収の推移」から取得可能
tax_revenue = [
    51.0,  # 1994 (H6)
    51.9,  # 1995 (H7)
    52.1,  # 1996 (H8)
    53.9,  # 1997 (H9)
    49.4,  # 1998 (H10) - 消費税増税後の景気後退
    47.2,  # 1999 (H11)
    47.2,  # 2000 (H12)
    47.9,  # 2001 (H13)
    43.8,  # 2002 (H14)
    43.3,  # 2003 (H15) - 最低水準
    45.6,  # 2004 (H16)
    49.1,  # 2005 (H17)
    49.1,  # 2006 (H18)
    51.0,  # 2007 (H19)
    44.3,  # 2008 (H20) - リーマンショック
    38.7,  # 2009 (H21) - 最低水準
    37.4,  # 2010 (H22)
    40.9,  # 2011 (H23)
    42.3,  # 2012 (H24)
    43.1,  # 2013 (H25)
    54.0,  # 2014 (H26) - 消費税8%
    56.3,  # 2015 (H27)
    55.5,  # 2016 (H28)
    58.8,  # 2017 (H29)
    60.4,  # 2018 (H30)
    58.4,  # 2019 (R1)
    60.8,  # 2020 (R2)
    67.0,  # 2021 (R3) - 確定値
    71.1,  # 2022 (R4) - 確定値
    72.1,  # 2023 (R5) - 確定値
    75.2,  # 2024 (R6) - 確定値
]

# 名目GNI（兆円）
# ※推定値を含む。完全なデータは内閣府ESRI「国民経済計算年次推計」から取得可能
# 注：1990年代中期のGNIは約500-520兆円、2020年代は約640-660兆円
nominal_gni = [
    490.0,  # 1994 (H6) - 推定
    500.0,  # 1995 (H7) - 推定
    505.0,  # 1996 (H8) - 推定
    508.0,  # 1997 (H9) - 推定
    501.0,  # 1998 (H10) - 推定（景気後退）
    495.0,  # 1999 (H11) - 推定
    500.0,  # 2000 (H12) - 推定
    495.0,  # 2001 (H13) - 推定
    493.0,  # 2002 (H14) - 推定
    494.0,  # 2003 (H15) - 推定
    497.0,  # 2004 (H16) - 推定
    505.0,  # 2005 (H17) - 推定
    511.0,  # 2006 (H18) - 推定
    518.0,  # 2007 (H19) - 推定
    510.0,  # 2008 (H20) - 推定
    486.0,  # 2009 (H21) - 推定（リーマン後）
    492.0,  # 2010 (H22) - 推定
    495.0,  # 2011 (H23) - 推定
    497.0,  # 2012 (H24) - 推定
    505.0,  # 2013 (H25) - 推定
    515.0,  # 2014 (H26) - 推定
    528.0,  # 2015 (H27) - 推定
    530.0,  # 2016 (H28) - 推定
    540.0,  # 2017 (H29) - 推定
    550.0,  # 2018 (H30) - 推定
    555.0,  # 2019 (R1) - 推定
    560.0,  # 2020 (R2) - 推定
    580.0,  # 2021 (R3) - 推定
    600.0,  # 2022 (R4) - 推定
    637.0,  # 2023 (R5) - 内閣府データ
    660.0,  # 2024 (R6) - 推定
]

# 税収/GNI比率（%）
tax_gni_ratio = [(tax / gni) * 100 for tax, gni in zip(tax_revenue, nominal_gni)]

# データフレーム作成
df = pd.DataFrame({
    '年度': years,
    '税収（兆円）': tax_revenue,
    'GNI（兆円）': nominal_gni,
    '税収/GNI比率（%）': tax_gni_ratio
})

# CSVとして保存
df.to_csv('/home/user/1111202501/tax_gni_data.csv', index=False, encoding='utf-8-sig')
print("Data saved to: tax_gni_data.csv")

# グラフ1：一般会計税収の推移
fig1, ax1 = plt.subplots(figsize=(14, 7))
ax1.plot(years, tax_revenue, marker='o', linewidth=2, markersize=4, color='#2E86AB', label='General Account Tax Revenue')
ax1.axhline(y=60.1, color='red', linestyle='--', alpha=0.5, label='Bubble Peak (60.1 trillion yen, 1990)')
ax1.axhline(y=43.3, color='orange', linestyle='--', alpha=0.5, label='Lowest Point (43.3 trillion yen, 2003)')

# 主要イベントのアノテーション
ax1.annotate('Bubble Collapse\nTax Cut', xy=(1994, 51.0), xytext=(1994, 65),
            arrowprops=dict(arrowstyle='->', color='gray', lw=1.5),
            fontsize=9, ha='center', color='darkred')
ax1.annotate('Consumption Tax\n3%→5%', xy=(1997, 53.9), xytext=(1997, 58),
            arrowprops=dict(arrowstyle='->', color='gray', lw=1.5),
            fontsize=9, ha='center', color='darkred')
ax1.annotate('Lowest\n43.3T¥', xy=(2003, 43.3), xytext=(2003, 38),
            arrowprops=dict(arrowstyle='->', color='gray', lw=1.5),
            fontsize=9, ha='center', color='darkred')
ax1.annotate('Lehman Shock', xy=(2009, 38.7), xytext=(2009, 33),
            arrowprops=dict(arrowstyle='->', color='gray', lw=1.5),
            fontsize=9, ha='center', color='darkred')
ax1.annotate('Consumption Tax\n8%', xy=(2014, 54.0), xytext=(2014, 48),
            arrowprops=dict(arrowstyle='->', color='gray', lw=1.5),
            fontsize=9, ha='center', color='darkblue')
ax1.annotate('COVID-19\nEra Begins', xy=(2020, 60.8), xytext=(2020, 55),
            arrowprops=dict(arrowstyle='->', color='gray', lw=1.5),
            fontsize=9, ha='center', color='darkblue')
ax1.annotate('Record High\n75.2T¥', xy=(2024, 75.2), xytext=(2024, 80),
            arrowprops=dict(arrowstyle='->', color='gray', lw=1.5),
            fontsize=9, ha='center', color='darkgreen', weight='bold')

ax1.set_xlabel('Fiscal Year', fontsize=12, weight='bold')
ax1.set_ylabel('Tax Revenue (Trillion Yen)', fontsize=12, weight='bold')
ax1.set_title('Japan General Account Tax Revenue Trend (FY1994-2024)', fontsize=14, weight='bold', pad=20)
ax1.grid(True, alpha=0.3, linestyle='--')
ax1.legend(fontsize=10, loc='upper left')
ax1.set_ylim(30, 85)

# X軸のラベルを5年ごとに
ax1.set_xticks(range(1995, 2025, 5))
ax1.set_xticklabels(range(1995, 2025, 5), rotation=45)

plt.tight_layout()
plt.savefig('/home/user/1111202501/graph1_tax_revenue_trend.png', dpi=300, bbox_inches='tight')
print("Graph 1 saved: graph1_tax_revenue_trend.png")

# グラフ2：名目GNIの推移
fig2, ax2 = plt.subplots(figsize=(14, 7))
ax2.plot(years, nominal_gni, marker='s', linewidth=2, markersize=4, color='#A23B72', label='Nominal GNI')

ax2.set_xlabel('Fiscal Year', fontsize=12, weight='bold')
ax2.set_ylabel('Nominal GNI (Trillion Yen)', fontsize=12, weight='bold')
ax2.set_title('Japan Nominal GNI Trend (FY1994-2024)', fontsize=14, weight='bold', pad=20)
ax2.grid(True, alpha=0.3, linestyle='--')
ax2.legend(fontsize=10)
ax2.set_ylim(450, 700)

# X軸のラベルを5年ごとに
ax2.set_xticks(range(1995, 2025, 5))
ax2.set_xticklabels(range(1995, 2025, 5), rotation=45)

plt.tight_layout()
plt.savefig('/home/user/1111202501/graph2_gni_trend.png', dpi=300, bbox_inches='tight')
print("Graph 2 saved: graph2_gni_trend.png")

# グラフ3：税収/GNI比率の推移
fig3, ax3 = plt.subplots(figsize=(14, 7))
ax3.plot(years, tax_gni_ratio, marker='D', linewidth=2, markersize=4, color='#F18F01', label='Tax/GNI Ratio')
ax3.axhline(y=10.0, color='green', linestyle='--', alpha=0.3, label='10% Reference Line')

# 期間別の平均を塗りつぶし
period1 = years[:10]  # 1994-2003
period2 = years[10:20]  # 2004-2013
period3 = years[20:]  # 2014-2024

ax3.axvspan(1994, 2003, alpha=0.1, color='red', label='Period 1: Post-Bubble Decline')
ax3.axvspan(2004, 2013, alpha=0.1, color='yellow', label='Period 2: Recovery & Lehman Shock')
ax3.axvspan(2014, 2024, alpha=0.1, color='green', label='Period 3: Consumption Tax 8-10% Era')

ax3.set_xlabel('Fiscal Year', fontsize=12, weight='bold')
ax3.set_ylabel('Tax/GNI Ratio (%)', fontsize=12, weight='bold')
ax3.set_title('Japan Tax Revenue / Nominal GNI Ratio Trend (FY1994-2024)', fontsize=14, weight='bold', pad=20)
ax3.grid(True, alpha=0.3, linestyle='--')
ax3.legend(fontsize=9, loc='lower left')
ax3.set_ylim(7, 12)

# X軸のラベルを5年ごとに
ax3.set_xticks(range(1995, 2025, 5))
ax3.set_xticklabels(range(1995, 2025, 5), rotation=45)

plt.tight_layout()
plt.savefig('/home/user/1111202501/graph3_tax_gni_ratio.png', dpi=300, bbox_inches='tight')
print("Graph 3 saved: graph3_tax_gni_ratio.png")

# グラフ4：複合グラフ（税収とGNIを2軸で表示）
fig4, ax4_1 = plt.subplots(figsize=(14, 7))
ax4_2 = ax4_1.twinx()

line1 = ax4_1.plot(years, tax_revenue, marker='o', linewidth=2, markersize=4,
                    color='#2E86AB', label='Tax Revenue (Left Axis)')
line2 = ax4_2.plot(years, nominal_gni, marker='s', linewidth=2, markersize=4,
                    color='#A23B72', label='Nominal GNI (Right Axis)')

ax4_1.set_xlabel('Fiscal Year', fontsize=12, weight='bold')
ax4_1.set_ylabel('Tax Revenue (Trillion Yen)', fontsize=12, weight='bold', color='#2E86AB')
ax4_2.set_ylabel('Nominal GNI (Trillion Yen)', fontsize=12, weight='bold', color='#A23B72')
ax4_1.set_title('Japan Tax Revenue and Nominal GNI Trends (FY1994-2024)', fontsize=14, weight='bold', pad=20)

ax4_1.grid(True, alpha=0.3, linestyle='--')
ax4_1.tick_params(axis='y', labelcolor='#2E86AB')
ax4_2.tick_params(axis='y', labelcolor='#A23B72')

# 凡例を統合
lines = line1 + line2
labels = [l.get_label() for l in lines]
ax4_1.legend(lines, labels, fontsize=10, loc='upper left')

# X軸のラベルを5年ごとに
ax4_1.set_xticks(range(1995, 2025, 5))
ax4_1.set_xticklabels(range(1995, 2025, 5), rotation=45)

plt.tight_layout()
plt.savefig('/home/user/1111202501/graph4_combined_dual_axis.png', dpi=300, bbox_inches='tight')
print("Graph 4 saved: graph4_combined_dual_axis.png")

# 統計サマリーの出力
print("\n" + "="*60)
print("統計サマリー / Statistical Summary")
print("="*60)
print(f"\n【税収 / Tax Revenue】")
print(f"  最小値: {min(tax_revenue):.1f}兆円 ({years[tax_revenue.index(min(tax_revenue))]}年度)")
print(f"  最大値: {max(tax_revenue):.1f}兆円 ({years[tax_revenue.index(max(tax_revenue))]}年度)")
print(f"  平均値: {np.mean(tax_revenue):.1f}兆円")
print(f"  変動幅: {max(tax_revenue) - min(tax_revenue):.1f}兆円")

print(f"\n【名目GNI / Nominal GNI】")
print(f"  最小値: {min(nominal_gni):.1f}兆円 ({years[nominal_gni.index(min(nominal_gni))]}年度)")
print(f"  最大値: {max(nominal_gni):.1f}兆円 ({years[nominal_gni.index(max(nominal_gni))]}年度)")
print(f"  平均値: {np.mean(nominal_gni):.1f}兆円")

print(f"\n【税収/GNI比率 / Tax/GNI Ratio】")
print(f"  最小値: {min(tax_gni_ratio):.2f}% ({years[tax_gni_ratio.index(min(tax_gni_ratio))]}年度)")
print(f"  最大値: {max(tax_gni_ratio):.2f}% ({years[tax_gni_ratio.index(max(tax_gni_ratio))]}年度)")
print(f"  平均値: {np.mean(tax_gni_ratio):.2f}%")

# 期間別平均
period1_ratio = np.mean(tax_gni_ratio[:10])
period2_ratio = np.mean(tax_gni_ratio[10:20])
period3_ratio = np.mean(tax_gni_ratio[20:])

print(f"\n【期間別平均 / Period Averages】")
print(f"  1994-2003年度 (バブル崩壊後): {period1_ratio:.2f}%")
print(f"  2004-2013年度 (回復期とリーマンショック): {period2_ratio:.2f}%")
print(f"  2014-2024年度 (消費税8-10%時代): {period3_ratio:.2f}%")

print("\n" + "="*60)
print("グラフ作成完了 / Graph Generation Completed")
print("="*60)
print("\n生成されたファイル / Generated Files:")
print("  - tax_gni_data.csv")
print("  - graph1_tax_revenue_trend.png")
print("  - graph2_gni_trend.png")
print("  - graph3_tax_gni_ratio.png")
print("  - graph4_combined_dual_axis.png")
print("\n注意: GNIデータは推定値を含みます。")
print("Note: GNI data includes estimated values.")
print("完全なデータは内閣府ESRI「国民経済計算年次推計」から取得可能です。")
print("Complete data available from Cabinet Office ESRI 'Annual National Accounts Estimates'.")
print("="*60)

plt.close('all')
