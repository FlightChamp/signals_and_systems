# 02. Sampling Rate에 따른 음성 신호 비교

직접 녹음한 음성 하나를 8 kHz, 16 kHz, 22.05 kHz로 변환해 들어 보고, spectrogram과 평균 스펙트럼으로 무엇이 남고 무엇이 사라지는지 비교했습니다.
청취 소감을 수치로 다시 확인하고, Sampling theorem(Nyquist frequency, 실제 필터의 transition band)과 연결하는 데 초점을 두었습니다.

## 문제 정의
- **입력**: 본인 음성 “저는 이번 신시 기말공부를 열심히 하겠습니다.” (원본 48 kHz, 4.8초)
- **처리**: 같은 원본에서 세 가지 sampling rate로 각각 변환 (`librosa.resample`, `soxr_hq`)
- **비교**: 같은 음량으로 청취, spectrogram, 평균 스펙트럼, 같은 4 ms 구간의 sample 개수

| 설계 결정 | 이유 |
|-----------|------|
| `librosa.load(..., sr=None)` | 지정하지 않으면 22,050 Hz로 바뀌어 원본 비교가 불가능 |
| 모든 버전을 **같은 원본**에서 변환 | 8k → 16k처럼 연쇄 변환하면 이미 잃은 정보가 섞임 |
| 공통 gain + `normalize=False`로 재생 | `IPython.display.Audio`의 기본값은 버전마다 따로 음량을 맞춰 공정한 비교가 안 됨 |
| STFT 창을 **시간**(25 ms)으로 고정 + 공통 dB 기준 | 샘플 수로 고정하면 sampling rate마다 해상도가 달라짐 |

## 실행
[Google Colab](https://colab.research.google.com/)에서 `sampling_rate_comparison.ipynb`를 열고 1~5번 셀을 차례로 실행합니다.
2번 셀에서 녹음 파일(44.1/48 kHz 권장)을 업로드하고, 5번 셀에 직접 들은 소감을 입력하면 보고서(docx)가 생성됩니다. 6번 셀은 aliasing 확인용 선택 실험입니다.

## 주요 결과

**1. 변환 결과**: 길이는 모두 4.80초로 같고, sample 수는 sampling rate에 정확히 비례합니다.

| 버전 | Sampling rate | Nyquist frequency | Sample 수 | Ts = 1/fs |
|------|---------------|-------------------|-----------|-----------|
| 원본 | 48,000 Hz | 24,000 Hz | 230,400 | 20.8 μs |
| 8 kHz | 8,000 Hz | 4,000 Hz | 38,400 | 125.0 μs |
| 16 kHz | 16,000 Hz | 8,000 Hz | 76,800 | 62.5 μs |
| 22.05 kHz | 22,050 Hz | 11,025 Hz | 105,840 | 45.4 μs |

**2. Spectrogram**: 각 버전은 Nyquist frequency(fs/2) 위가 비어 있습니다 (회색 = 표현할 수 없는 대역).

![spectrogram](fig1_spectrogram.png)

**3. 평균 스펙트럼과 transition band**: 세 버전 모두 Nyquist frequency 아래에서는 원본과 겹치다가, Nyquist의 약 95% 지점부터 급격히 떨어집니다.

| 버전 | Nyquist의 87.5~95% 대역 | 95~100% 대역 |
|------|------------------------|--------------|
| 8 kHz | 95.5% 유지 | 12.0% 유지 |
| 16 kHz | 95.5% 유지 | 10.3% 유지 |
| 22.05 kHz | 93.6% 유지 | 10.1% 유지 |

![avg spectrum](fig2_avg_spectrum.png)

> 평균 스펙트럼은 노트북 밖에서 추가로 분석한 결과입니다 (각 파일을 원래 sampling rate에서 Welch 방법, 40 ms 창으로 계산).

**4. 청취 비교** (본인 청취)
- **8 kHz**: 내용 이해에는 문제가 없지만 전체적으로 먹먹했고, '신시', '열심히', '습니다'의 ㅅ과 숨소리가 흐릿했음
- **16 kHz vs 22.05 kHz**: 16 kHz부터 선명해졌고, 22.05 kHz와는 뚜렷한 차이를 느끼기 어려웠음
- **수치로 확인**: 원본 음성 에너지의 약 97.6%가 4 kHz 아래, 4~8 kHz는 2.0%, 8~11 kHz는 0.3%. 8 kHz가 잃는 2%는 작지만 자음의 또렷함을 만드는 성분이고, 16 kHz와 22.05 kHz의 차이(0.3%)는 귀로 구별하기 어려운 수준

## 배운 점
- Nyquist frequency(fs/2)는 그 sampling rate로 표현할 수 있는 주파수의 상한이며, 그 위의 정보는 변환하는 순간 사라진다.
- Sampling rate를 높이면 표현 범위는 넓어지지만, **체감 음질의 차이는 원래 신호의 에너지 분포에 달려 있다.** 음성은 에너지가 저주파에 몰려 있어 16 kHz 이상에서는 차이가 작다.
- 실제 anti-aliasing 필터는 수직으로 끊기지 않고 Nyquist 직전부터 경사(transition band)를 가진다. 그래서 실제로는 **최대 주파수의 2배보다 여유 있게** sampling해야 한다 (Sampling theorem 과제와 연결).
- 8 kHz가 답답한 이유는 aliasing이 아니라 대역 제한이다. librosa는 변환 전에 LPF를 적용하며, LPF 없이 sample만 건너뛰면 고주파가 저주파로 접혀 들어온다 (6번 셀).

## 한계
- 청취 비교는 한 사람, 한 문장, 한 가지 재생 환경(이어폰)의 주관적 판단
- 개인정보 보호를 위해 녹음 파일(wav)은 저장소에 포함하지 않음
