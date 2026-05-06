document.addEventListener('DOMContentLoaded', () => {
    // 탭 전환 로직
    const navDashboard = document.getElementById('nav-dashboard');
    const navAnalytics = document.getElementById('nav-analytics');
    const dashboardSection = document.getElementById('dashboard-section');
    const analyticsSection = document.getElementById('analytics-section');
    const cardsSection = document.querySelector('.status-cards');
    const pageTitle = document.getElementById('page-title');

    navDashboard.addEventListener('click', () => {
        navDashboard.classList.add('active');
        navAnalytics.classList.remove('active');
        dashboardSection.classList.remove('hidden');
        cardsSection.classList.remove('hidden');
        analyticsSection.classList.add('hidden');
        pageTitle.innerText = '매장 실시간 모니터링';
    });

    navAnalytics.addEventListener('click', () => {
        navAnalytics.classList.add('active');
        navDashboard.classList.remove('active');
        dashboardSection.classList.add('hidden');
        cardsSection.classList.add('hidden');
        analyticsSection.classList.remove('hidden');
        pageTitle.innerText = '피플 애널리틱스 인사이트';
    });

    // 실시간 시계
    function updateTime() {
        const now = new Date();
        const options = { year: 'numeric', month: '2-digit', day: '2-digit', weekday: 'long', hour: '2-digit', minute: '2-digit', second: '2-digit' };
        document.getElementById('current-time').innerText = now.toLocaleString('ko-KR', options);
    }
    setInterval(updateTime, 1000);
    updateTime();

    // 시뮬레이션 데이터
    const scenarios = [
        { traffic: '매우 높음', track: 'Power Up Beat', genre: 'Upbeat Pop (128 BPM)', mode: '유인 운영 (추천)', fatigue: 45, logs: ['[AI] 고객 유입 급증 감지', '[Action] 빠른 템포 BGM 전환'] },
        { traffic: '보통', track: 'Deep Focus', genre: 'Lo-fi HipHop (90 BPM)', mode: '유인 운영', fatigue: 25, logs: ['[AI] 안정적인 흐름 유지 중', '[Action] 집중력 향상 BGM 유지'] },
        { traffic: '낮음', track: 'Healing Forest', genre: 'Ambient (75 BPM)', mode: '무인 모드 전환 가능', fatigue: 15, logs: ['[AI] 방문객 감소 감지', '[Action] 근무자 휴식 모드 제안'] }
    ];

    let currentScenarioIdx = 0;

    function runSimulation() {
        const scenario = scenarios[currentScenarioIdx];
        
        // UI 업데이트
        document.getElementById('traffic-value').innerText = scenario.traffic;
        document.getElementById('track-name').innerText = scenario.track;
        document.getElementById('track-genre').innerText = scenario.genre;
        document.getElementById('mode-text').innerText = scenario.mode;
        document.getElementById('fatigue-value').innerText = scenario.fatigue + '%';
        
        // 게이지 업데이트
        const gaugeOffset = 125.6 * (1 - scenario.fatigue / 100);
        document.getElementById('gauge-path').style.strokeDashoffset = gaugeOffset;

        // 로그 업데이트
        const logContainer = document.getElementById('ai-logs');
        logContainer.innerHTML = '';
        scenario.logs.forEach(log => {
            const div = document.createElement('div');
            div.className = 'log-entry';
            div.innerText = log;
            logContainer.appendChild(div);
        });

        currentScenarioIdx = (currentScenarioIdx + 1) % scenarios.length;
    }

    setInterval(runSimulation, 5000); // 5초마다 시나리오 변경
    runSimulation();
});
