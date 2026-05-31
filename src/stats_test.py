# src/stats_test.py
import scipy.stats as stats

def ttest_ind(group1, group2, alternative="greater"):
    """
    독립표본 T-검정 (Welch)을 수행하고 t통계량과 p값을 반환합니다.
    alternative: 'greater' | 'less' | 'two-sided'
    """
    t_stat, p_val = stats.ttest_ind(group1, group2, equal_var=False, alternative=alternative)
    return t_stat, p_val

def ttest_1samp(sample, popmean, alternative="greater"):
    """
    단일표본 T-검정을 수행하고 t통계량과 p값을 반환합니다.
    """
    t_stat, p_val = stats.ttest_1samp(sample, popmean, alternative=alternative)
    return t_stat, p_val

def chi2_test(contingency_table):
    """
    카이제곱 검정을 수행하고 chi2통계량, p값, 자유도를 반환합니다.
    """
    chi2, p_val, dof, expected = stats.chi2_contingency(contingency_table)
    return chi2, p_val, dof

def check_test_result(p_val, alpha=0.05):
    """
    가설검정 결과를 출력합니다.
    """
    if p_val < alpha:
        print(f"P-value: {p_val:.4e} < {alpha}")
        print("귀무가설(H0) 기각 → 대립가설 채택")
    else:
        print(f"P-value: {p_val:.4e} >= {alpha}")
        print("귀무가설(H0) 채택")