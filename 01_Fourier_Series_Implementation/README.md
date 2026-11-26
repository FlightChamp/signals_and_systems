# 01. Fourier Series 계산 함수 구현

주기 신호를 입력하면 Fourier 계수를 계산하고, 계수로부터 신호를 다시 복원하는 함수를 직접 구현했습니다.
정답을 알고 있는 강의 예제로 함수를 검증하고, 구현 과정에서 발견한 수치 계산의 한계를 분석했습니다.

## 문제 정의
- **입력**: 주기 신호 `x(t)` (Python 함수), 주기 `T0`, 최대 차수 `M`, 적분 구간 수 `N`
- **출력**: Fourier 계수 `a_k` (k = −M … M), 복원 신호 `x_M(t)`
- **방법**: Analysis equation의 적분을 한 주기를 N칸으로 나눈 넓이의 합으로 근사

| 함수 | 역할 | 대응 개념 |
|------|------|-----------|
| `fourier_series()` | 계수 a_k 계산 | Analysis equation |
| `reconstruct()` | 계수로 신호 합성 | Synthesis equation, Partial sum |
| `lowpass()` | \|kω₀\| < ωc 인 계수만 남김 | Ideal LPF = Truncation |

## 실행
```bash
pip install numpy matplotlib
python fourier_series.py
```
터미널에 실험 결과가 출력되고, 같은 폴더에 그림 4장이 저장됩니다.

## 주요 결과

**1. 함수 검증과 LPF** — `0.7cos t + cos 2t + 0.85cos 4t`의 계수가 이론값과 일치 (오차 약 10⁻¹⁶). cutoff 3으로 계수를 자르자 `cos 4t`만 제거됨.

![exp1](fig1_cos_lpf.png)

**2. 사각펄스열과 Gibbs 현상** — 계수가 `D·sinc(Dk)`와 일치. M을 늘리면 RMSE는 계속 줄지만 최대 overshoot는 약 9%에서 멈춤.

| M | 1 | 3 | 7 | 21 | 51 |
|---|---|---|---|---|---|
| RMSE | 0.2176 | 0.1576 | 0.1123 | 0.0678 | 0.0441 |
| 최대 overshoot | 13.66% | 10.02% | 9.21% | 8.98% | 8.96% |

![exp2](fig2_pulse.png)

**3. Time shift** — 펄스를 지연시켜도 계수의 크기는 그대로이고, 위상만 −kω₀t₀로 선형 변화.

![exp3](fig3_shift.png)

**4. 수치 계산의 한계**
- 계산 지점이 펄스의 불연속점에 정확히 놓이면 오차가 커짐 (N = 102에서는 오히려 중점법 오차가 더 큼)
- N이 2M보다 작으면 서로 다른 주파수 성분을 구분하지 못해 계수가 반복됨 (N = 8, M = 7)

![exp4](fig4_limits.png)

## 배운 점
- 평균 오차(RMSE)는 줄어도 불연속점의 overshoot는 사라지지 않는다 (Gibbs 현상).
- M은 사용할 주파수 범위를, N은 계수 계산에 쓰는 시간 지점 수를 정하며 서로 다른 역할을 한다.
- 연속적인 수식을 유한한 계산으로 옮기는 순간 sampling·aliasing과 비슷한 새로운 문제가 생긴다.

## 한계
- 입력 신호의 주기를 미리 알아야 함
- Impulse train처럼 넓이로 정의되는 신호는 처리하지 못함
