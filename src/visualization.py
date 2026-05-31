# src/visualization.py
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

RED = "#e74c3c"
GRAY = "#d2d2d2"

def visualize_t_test(t_stat, df_degree, alpha=0.05):
    """
    T-검정 결과를 t분포 위에 시각화합니다.
    t_stat: T-통계량
    df_degree: 자유도
    alpha: 유의수준 (기본값: 0.05)
    """
    max_range = max(8, abs(t_stat) + 1)
    x = np.linspace(-max_range, max_range, 1000)
    y = stats.t.pdf(x, df_degree)
    critical_value = stats.t.ppf(1 - alpha, df_degree)

    plt.figure(figsize=(6, 4))
    plt.plot(x, y, color="black", label="T-분포 (H0)")
    plt.fill_between(x, y, color=GRAY, alpha=0.1)
    plt.fill_between(x, y, where=(x >= critical_value), color=RED, alpha=0.3, label=f"기각역 (α={alpha*100:.0f}%)")
    plt.axvline(x=critical_value, color=RED, linestyle="--", linewidth=1)
    plt.axvline(x=t_stat, color="blue", linestyle="-", linewidth=1, label=f"검정통계량 (t={t_stat:.2f})")
    plt.legend(fontsize=10, loc="upper right")
    plt.title(f"T-검정 시각화 (t={t_stat:.2f})", fontsize=14, pad=14, weight="bold")
    plt.show()

def visualize_chi2_test(chi2_stat, df_degree, alpha=0.05):
    """
    카이제곱 검정 결과를 카이제곱 분포 위에 시각화합니다.
    chi2_stat: 카이제곱 통계량
    df_degree: 자유도
    alpha: 유의수준 (기본값: 0.05)
    """
    max_range = max(15, chi2_stat + 5)
    x = np.linspace(0, max_range, 1000)
    y = stats.chi2.pdf(x, df_degree)
    critical_value = stats.chi2.ppf(1 - alpha, df_degree)

    plt.figure(figsize=(6, 4))
    plt.plot(x, y, color="black", label="카이제곱 분포 (H0)")
    plt.fill_between(x, y, color=GRAY, alpha=0.1)
    plt.fill_between(x, y, where=(x >= critical_value), color=RED, alpha=0.3, label=f"기각역 (α={alpha*100:.0f}%)")
    plt.axvline(x=critical_value, color=RED, linestyle="--", linewidth=1)
    plt.axvline(x=chi2_stat, color="blue", linestyle="-", linewidth=1, label=f"검정통계량 (χ²={chi2_stat:.2f})")
    plt.legend(fontsize=10, loc="upper right")
    plt.title(f"카이제곱 검정 시각화 (χ²={chi2_stat:.2f})", fontsize=14, pad=14, weight="bold")
    plt.show()