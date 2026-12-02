# 03. Complex Exponential e^{jω₀t} 시각화

Fourier transform의 기본 단위인 complex exponential $e^{j\omega_0 t}$를 Matplotlib로 네 가지 관점에서 그렸습니다.
그림마다 대응하는 수식을 수치로 검증하고, 강의에서 배운 Fourier transform 성질(frequency shift, cosine 곱)과 연결했습니다.

![rotation](fig5_rotation.gif)

## 문제 정의
- **대상**: $x(t) = e^{j\omega_0 t} = \cos\omega_0 t + j\sin\omega_0 t$ (ω₀ = 2π rad/s, 주기 T₀ = 1 s)
- **목표**: 복소수 값을 갖는 신호를 시간축·복소평면·주파수축에서 각각 시각화하고, 그림이 보여 주는 성질을 수식과 수치로 확인

| 그림 | 보는 것 | 강의 연결 |
|------|---------|-----------|
| 1. 3D 나선 | 시간축을 따라 복소평면 위를 도는 궤적, 세 방향 투영 = cos / sin / 단위원 | Euler 공식 |
| 2. 복소평면 회전 | +ω₀는 반시계, −ω₀는 시계 방향 | Complex conjugate |
| 3. cos 분해 | 반대로 도는 두 phasor의 합 = 실수축 위의 cos | Cosine을 곱한 신호의 transform |
| 4. Spectrum | 길이 T의 e^{jω₀t} → ω₀로 이동한 sinc → T→∞에서 2πδ(ω−ω₀) | Frequency shift |

## 실행
[Google Colab](https://colab.research.google.com/)에서 `complex_exponential.ipynb`를 열고 `런타임 → 모두 실행`을 누릅니다.
`figures/` 폴더에 그림 5개(PNG 4장, GIF 1개)가 저장되고, 마지막 셀에서 zip으로 다운로드됩니다.

## 주요 결과

**1. 3D 나선**: 시간 방향에서 보면 단위원, 실수축 방향 그림자는 cos, 허수축 방향 그림자는 sin입니다.

![helix](fig1_helix_3d.png)

**2. 음의 주파수**: $e^{-j\omega_0 t}$는 같은 속도로 반대 방향으로 돕니다. 음의 주파수는 "반대 방향 회전"이라는 물리적 의미를 갖습니다.

![complex plane](fig2_complex_plane.png)

**3. cos = 두 phasor의 합**: $\cos\omega_0 t = \frac{1}{2}e^{j\omega_0 t} + \frac{1}{2}e^{-j\omega_0 t}$. 두 phasor의 허수부는 항상 상쇄되어 합은 실수축 위에만 있습니다. 실수 신호의 spectrum이 ±ω₀에 대칭으로 나타나는 이유입니다.

![euler cos](fig3_euler_cos.png)

**4. Spectrum**: 길이 T로 자른 $e^{j\omega_0 t}$는 rectangle × $e^{j\omega_0 t}$이므로, rectangle의 spectrum(sinc)에 frequency shift를 적용하면
$X(\omega) = T\,\mathrm{sinc}\!\left(\frac{(\omega-\omega_0)T}{2\pi}\right)$ 입니다. T가 길수록 폭이 1/T로 좁아져 $2\pi\delta(\omega-\omega_0)$에 가까워집니다.

![spectrum](fig4_spectrum.png)

**5. 수치 검증** (노트북 [2]번 셀)

| 검증 항목 | 결과 |
|-----------|------|
| \|e^{jω₀t}\| = 1 | 최대 오차 2.2 × 10⁻¹⁶ |
| Re = cos, Im = sin | 최대 오차 0 |
| 주기 T₀ = 2π/ω₀ | 최대 오차 3.9 × 10⁻¹⁵ |
| cos = (e^{+jω₀t} + e^{−jω₀t}) / 2 | 최대 오차 0 |
| 정의식 수치 적분 vs 해석해(이동된 sinc) | 상대 오차 3.2 × 10⁻⁷ ~ 2.9 × 10⁻⁶ (T = 20, 5, 2 s) |
| Spectrum 최댓값 위치 | ω/ω₀ = 1.0000 (세 길이 모두) |

## 배운 점
- $e^{j\omega_0 t}$는 "크기 1을 유지하며 일정한 속도로 도는 점"이고, cos·sin은 그 회전을 한 축에 비춘 그림자다.
- 음의 주파수는 수학적 편의가 아니라 회전 방향의 차이이며, 실수 신호는 반대로 도는 두 회전의 합이라서 spectrum이 ±ω₀에 대칭으로 나타난다.
- 무한히 긴 $e^{j\omega_0 t}$의 transform은 impulse지만, 실제로 관찰하는 유한 길이 신호는 rectangle과의 곱이라 sinc 형태로 퍼진다. 관찰 시간이 길수록 주파수 분해능이 좋아진다.

## 한계
- 그림 4 오른쪽의 impulse는 이론값을 화살표로 표시한 것이며, 수치 계산은 유한 길이(T = 2, 5, 20 s)까지만 수행
- 수치 적분은 정의식을 Riemann 합으로 근사한 것이므로 sampling 간격(400 Hz)에 따라 작은 오차가 있음
