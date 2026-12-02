# Signals and Systems

2026-2학기 **신호와시스템** (한국외국어대학교 Language & AI 융합학부) 수업에서 수행한 과제 모음입니다.
수업에서 배운 수학적 개념을 직접 코드로 구현하고, 이론값과 비교해 검증하는 데 초점을 두었습니다.

## Projects

| # | 주제 | 핵심 내용 | 사용 기술 |
|---|------|-----------|-----------|
| 01 | [Fourier Series 계산 함수 구현](./01_Fourier_Series_Implementation) | Analysis/Synthesis equation 직접 구현, 강의 예제로 검증, Gibbs 현상과 수치 계산의 한계 분석 | Python, NumPy, Matplotlib |
| 02 | [Sampling Rate에 따른 음성 신호 비교](./02_Sampling_Rate_Comparison) | 본인 음성을 8 / 16 / 22.05 kHz로 변환해 청취·spectrogram 비교, Nyquist frequency와 실제 필터의 transition band 측정 | Python, librosa, Google Colab |
| 03 | [Complex Exponential e^{jω₀t} 시각화](./03_Complex_Exponential) | 3D 나선·복소평면 회전·cos 분해·spectrum으로 e^{jω₀t} 시각화, frequency shift를 수치 적분으로 검증 | Python, NumPy, Matplotlib, Google Colab |

## Repository Structure

```
Signals_and_Systems/
├── README.md
├── 01_Fourier_Series_Implementation/
│   ├── README.md            # 과제 요약 (문제 정의, 결과, 배운 점)
│   ├── fourier_series.py    # 전체 코드
│   └── fig*.png             # 실행 결과 그림
├── 02_Sampling_Rate_Comparison/
│   ├── README.md                       # 과제 요약
│   ├── sampling_rate_comparison.ipynb  # Colab 노트북
│   └── fig*.png                        # 실행 결과 그림
└── 03_Complex_Exponential/
    ├── README.md                       # 과제 요약
    ├── complex_exponential.ipynb       # Colab 노트북 (실행 결과 포함)
    └── fig*.png, fig5_rotation.gif     # 실행 결과 그림, 애니메이션
```

## Author
이윤우 · [GitHub](https://github.com/FlightChamp) · [Velog](https://velog.io/@flight5529)
