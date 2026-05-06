import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib
from lifelines import KaplanMeierFitter
from sklearn.linear_model import LinearRegression
import os

# 결과 저장 폴더 설정
SAVE_DIR = 'analysis_results'
if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

def perform_did_analysis(df):
    """이중차분법(DiD) 분석 및 시각화"""
    print("DiD 분석 수행 중...")
    
    # 그룹별/시점별 평균 계산
    did_summary = df.groupby(['is_treatment', 'is_after'])['kindness_score'].mean().unstack()
    
    plt.figure(figsize=(10, 6))
    plt.plot([0, 1], did_summary.iloc[0], marker='o', label='통제 그룹 (변화 없음)', color='gray', linestyle='--')
    plt.plot([0, 1], did_summary.iloc[1], marker='o', label='처리 그룹 (BGM+무인화 도입)', color='#ff4b2b', linewidth=3)
    
    plt.xticks([0, 1], ['도입 전 (Pre)', '도입 후 (Post)'])
    plt.ylabel('평균 고객 친절도 점수')
    plt.title('이중차분법(DiD) 분석: BGM 및 무인화 도입에 따른 친절도 변화')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(SAVE_DIR, 'did_analysis.png'), dpi=300)
    plt.close()
    print("DiD 분석 완료: did_analysis.png")

def perform_regression_analysis(df):
    """다중회귀분석 수행"""
    print("회귀분석 수행 중...")
    
    X = df[['bgm_active', 'unmanned_ratio', 'revenue']]
    y = df['kindness_score']
    
    model = LinearRegression()
    model.fit(X, y)
    
    coeffs = pd.DataFrame({
        'Feature': X.columns,
        'Coefficient': model.coef_
    })
    
    plt.figure(figsize=(8, 5))
    colors = ['#4facfe', '#00f2fe', '#f093fb']
    plt.barh(coeffs['Feature'], coeffs['Coefficient'], color=colors)
    plt.xlabel('영향도 (계수 값)')
    plt.title('다중회귀분석: 친절도에 영향을 미치는 주요 요인')
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(SAVE_DIR, 'regression_analysis.png'), dpi=300)
    plt.close()
    print("회귀분석 완료: regression_analysis.png")

def perform_survival_analysis(df):
    """생존분석 (Kaplan-Meier) 수행"""
    print("생존분석 수행 중...")
    
    kmf = KaplanMeierFitter()
    plt.figure(figsize=(10, 7))
    
    colors = {'Optimal': '#00b09b', 'High-Stress': '#ff4b2b', 'Manual-Only': '#4facfe', 'Unmanaged': '#f093fb'}
    
    for mix in df['mix_type'].unique():
        mask = (df['mix_type'] == mix)
        kmf.fit(df[mask]['tenure_days'], event_observed=df[mask]['is_left'], label=mix)
        kmf.plot_survival_function(color=colors.get(mix, 'black'), linewidth=2)
        
    plt.title('환경 조합(Optimal Mix)별 근무자 생존 곡선 (이직 예측)')
    plt.xlabel('근무 기간 (일)')
    plt.ylabel('재직 유지 확률')
    plt.grid(True, alpha=0.2)
    plt.savefig(os.path.join(SAVE_DIR, 'survival_analysis.png'), dpi=300)
    plt.close()
    print("생존분석 완료: survival_analysis.png")

if __name__ == "__main__":
    # 데이터 로드
    try:
        did_data = pd.read_csv('did_data.csv')
        survival_data = pd.read_csv('survival_data.csv')
        
        perform_did_analysis(did_data)
        perform_regression_analysis(did_data)
        perform_survival_analysis(survival_data)
        
        print("\n모든 분석이 완료되었습니다. 결과는 analysis_results/ 폴더를 확인하세요.")
        
    except FileNotFoundError as e:
        print(f"오류: 데이터를 먼저 생성해주세요. ({e})")
