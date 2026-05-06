import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# 재현성을 위한 시드 설정
np.random.seed(42)

def generate_did_data(num_stores=20, days=180):
    """이중차분법(DiD) 분석을 위한 매장별 시계열 데이터 생성"""
    data = []
    start_date = datetime(2025, 1, 1)
    
    # 처리 그룹 (실험군): 90일 이후 BGM 도입 및 무인화 비중 조정 실시
    treatment_stores = range(0, num_stores // 2)
    # 통제 그룹 (대조군): 변화 없음
    
    for store_id in range(num_stores):
        is_treatment = store_id in treatment_stores
        
        for d in range(days):
            current_date = start_date + timedelta(days=d)
            is_after = d >= 90
            
            # 기본값 설정
            bgm_active = 1 if (is_treatment and is_after) else 0
            unmanned_ratio = 0.5 if (is_treatment and is_after) else 0.2
            
            # 성과 지표 생성 (노이즈 포함)
            # BGM은 친절도에 긍정적, 무인화는 결제 속도에 긍정적이나 친절도에는 약간 부정적일 수 있음
            base_kindness = 70 + np.random.normal(0, 5)
            kindness_impact = 10 if bgm_active else 0
            kindness_impact -= 5 if unmanned_ratio > 0.4 else 0
            kindness_score = max(0, min(100, base_kindness + kindness_impact))
            
            base_speed = 45 + np.random.normal(0, 3) # 초 단위 (낮을수록 좋음)
            speed_impact = -5 if unmanned_ratio > 0.4 else 0
            speed_impact -= 2 if bgm_active else 0 # 음악 리듬에 따른 속도 향상
            transaction_speed = max(20, base_speed + speed_impact)
            
            revenue = 1500000 + (200000 if is_after and is_treatment else 0) + np.random.normal(0, 100000)
            
            data.append({
                'store_id': store_id,
                'date': current_date,
                'is_treatment': 1 if is_treatment else 0,
                'is_after': 1 if is_after else 0,
                'bgm_active': bgm_active,
                'unmanned_ratio': unmanned_ratio,
                'kindness_score': kindness_score,
                'transaction_speed': transaction_speed,
                'revenue': revenue
            })
            
    return pd.DataFrame(data)

def generate_survival_data(num_employees=200):
    """생존분석용 근무자 근속 데이터 생성"""
    data = []
    
    # 환경 조합 (Optimal Mix vs Others)
    mix_types = ['Optimal', 'High-Stress', 'Manual-Only', 'Unmanaged']
    
    for emp_id in range(num_employees):
        mix = np.random.choice(mix_types, p=[0.3, 0.2, 0.3, 0.2])
        
        # 근속 기간 (위험 비율 설정)
        if mix == 'Optimal':
            # BGM 적절 + 적정 무인화: 근속 기간 김
            hazard = 0.005
        elif mix == 'High-Stress':
            # 빠른 BGM + 과도한 무인화: 근속 기간 짧음
            hazard = 0.02
        elif mix == 'Manual-Only':
            # BGM 없음 + 낮은 무인화: 보통
            hazard = 0.01
        else:
            # 관리 안 됨: 짧음
            hazard = 0.015
            
        # 지수 분포를 이용한 생존 시간 생성
        tenure_days = int(np.random.exponential(1/hazard))
        tenure_days = min(tenure_days, 365) # 최대 1년 관찰
        
        # 365일 도달 시 중도 절단(Censored), 아니면 이직(Event)
        is_left = 1 if tenure_days < 365 else 0
        
        data.append({
            'employee_id': emp_id,
            'mix_type': mix,
            'tenure_days': tenure_days,
            'is_left': is_left,
            'hourly_wage': 9860 + np.random.normal(500, 200),
            'fatigue_index': np.random.uniform(20, 80) if mix != 'Optimal' else np.random.uniform(10, 40)
        })
        
    return pd.DataFrame(data)

if __name__ == "__main__":
    print("가상 데이터 생성 중...")
    
    did_df = generate_did_data()
    did_df.to_csv('did_data.csv', index=False, encoding='utf-8-sig')
    print(f"DiD 데이터 저장 완료: did_data.csv ({len(did_df)} 행)")
    
    survival_df = generate_survival_data()
    survival_df.to_csv('survival_data.csv', index=False, encoding='utf-8-sig')
    print(f"생존분석 데이터 저장 완료: survival_data.csv ({len(survival_df)} 행)")
    
    print("데이터 생성 프로세스 종료.")
