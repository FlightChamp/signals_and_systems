import numpy as np
import matplotlib.pyplot as plt


def fourier_series(x, T0, M, N=1000, midpoint=True):
    w0 = 2 * np.pi / T0
    dt = T0 / N
    offset = 0.5 if midpoint else 0.0
    t = -T0 / 2 + (np.arange(N) + offset) * dt

    k = np.arange(-M, M + 1)
    a = np.zeros(len(k), dtype=complex)
    for i in range(len(k)):
        a[i] = np.sum(x(t) * np.exp(-1j * k[i] * w0 * t)) * dt / T0
    return k, a


def reconstruct(k, a, T0, t):
    w0 = 2 * np.pi / T0
    y = np.zeros(len(t), dtype=complex)
    for i in range(len(k)):
        y += a[i] * np.exp(1j * k[i] * w0 * t)
    return y


def lowpass(k, a, T0, wc):
    w0 = 2 * np.pi / T0
    H = (np.abs(k * w0) < wc).astype(float)   # k가 아니라 k*w0로 비교
    return a * H


def cos_signal(t):
    return 0.7 * np.cos(t) + np.cos(2 * t) + 0.85 * np.cos(4 * t)


T_P = 4.0
W_P = 2.0
D = W_P / T_P


def pulse(t):
    tt = (t + T_P / 2) % T_P - T_P / 2
    return (np.abs(tt) < W_P / 2).astype(float)


def shifted_pulse(t):
    return pulse(t - 0.5)


if __name__ == "__main__":
    # 1. cos 합 신호 + LPF
    print("[1] 0.7cos t + cos 2t + 0.85cos 4t")
    T0 = 2 * np.pi
    k, a = fourier_series(cos_signal, T0, M=5)
    for i in range(len(k)):
        print(f"  k={k[i]:+d}: {a[i].real:+.4f} {a[i].imag:+.4f}j")
    exact = np.zeros(len(k))
    exact[np.abs(k) == 1] = 0.35
    exact[np.abs(k) == 2] = 0.5
    exact[np.abs(k) == 4] = 0.425
    print("  max error:", np.max(np.abs(a - exact)))

    t1 = np.linspace(-np.pi, np.pi, 1000)
    y_lpf = reconstruct(k, lowpass(k, a, T0, wc=3), T0, t1).real
    print("  LPF vs 0.7cos t + cos 2t:", np.max(np.abs(y_lpf - (0.7 * np.cos(t1) + np.cos(2 * t1)))))

    plt.figure(figsize=(8, 4))
    plt.plot(t1, cos_signal(t1), label="input x(t)")
    plt.plot(t1, y_lpf, "--", label="LPF output (wc = 3)")
    plt.xlabel("t [s]"); plt.legend(); plt.grid(alpha=0.3)
    plt.title("Exp 1: keeping only |k w0| < 3 removes the cos 4t term")
    plt.tight_layout(); plt.savefig("fig1_cos_lpf.png", dpi=150); plt.close()

    # 2. 사각펄스
    print(f"\n[2] pulse  T0={T_P}, width={W_P}, D={D}")
    k, a = fourier_series(pulse, T_P, M=7)
    exact = D * np.sinc(D * k)
    print("  a_k       :", np.round(a.real, 4))
    print("  D sinc(Dk):", np.round(exact, 4))
    print("  max error :", np.max(np.abs(a - exact)))

    tt = -T_P / 2 + (np.arange(20000) + 0.5) * (T_P / 20000)
    print("   M |  RMSE  | overshoot(%) | max imag")
    for M in [1, 3, 7, 21, 51]:
        kM, aM = fourier_series(pulse, T_P, M, N=4000)
        y = reconstruct(kM, aM, T_P, tt)
        rmse = np.sqrt(np.mean((y.real - pulse(tt)) ** 2))
        over = (np.max(y.real) - 1) * 100
        print(f"  {M:2d} | {rmse:.4f} |    {over:6.2f}    | {np.max(np.abs(y.imag)):.1e}")

    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    ax[0].stem(k, a.real, basefmt="k-", label="computed a_k")
    u = np.linspace(-7, 7, 400)
    ax[0].plot(u, D * np.sinc(D * u), "r--", label="D sinc(Dk)")
    ax[0].set_xlabel("k"); ax[0].legend(); ax[0].set_title("Exp 2-1: coefficients")
    t2 = np.linspace(-6, 6, 3000)
    ax[1].plot(t2, pulse(t2), "k--", lw=1, label="original")
    for M in [1, 3, 7]:
        kM, aM = fourier_series(pulse, T_P, M)
        ax[1].plot(t2, reconstruct(kM, aM, T_P, t2).real, label=f"M = {M}")
    ax[1].set_xlabel("t [s]"); ax[1].set_ylim(-0.3, 1.4)
    ax[1].legend(loc="upper center", ncol=4, fontsize=8); ax[1].set_title("Exp 2-2: partial sum x_M(t)")
    plt.tight_layout(); plt.savefig("fig2_pulse.png", dpi=150); plt.close()

    # 3. time shift
    t0 = 0.5
    w0 = 2 * np.pi / T_P
    k, a = fourier_series(pulse, T_P, M=7)
    k, b = fourier_series(shifted_pulse, T_P, M=7)
    print(f"\n[3] time shift t0={t0}")
    print("  | |b_k| - |a_k| |       :", np.max(np.abs(np.abs(b) - np.abs(a))))
    print("  | b_k - a_k e^(-jkw0t0) |:", np.max(np.abs(b - a * np.exp(-1j * k * w0 * t0))))
    print("  k=1 magnitude, phase(deg):", round(abs(b[k == 1][0]), 4), round(np.degrees(np.angle(b[k == 1][0])), 1))

    nz = np.abs(a) > 1e-6
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    ax[0].stem(k, np.abs(b), basefmt="k-", label="|b_k| (shifted)")
    ax[0].plot(k, np.abs(a), "ro", mfc="none", ms=10, label="|a_k| (original)")
    ax[0].set_xlabel("k"); ax[0].legend(); ax[0].set_title("Exp 3-1: magnitude is the same")
    ax[1].plot(k[nz], np.unwrap(np.angle(b[nz]) - np.angle(a[nz])), "o", label="phase(b_k) - phase(a_k)")
    ax[1].plot(k, -k * w0 * t0, "r--", label="-k w0 t0 (theory)")
    ax[1].set_xlabel("k"); ax[1].set_ylabel("rad"); ax[1].legend(); ax[1].set_title("Exp 3-2: linear phase")
    plt.tight_layout(); plt.savefig("fig3_shift.png", dpi=150); plt.close()

    # 4. 수치 계산 한계
    print("\n[4] limits")
    ex = D * np.sinc(D * np.arange(-7, 8))
    for N in [100, 102, 1000, 10000]:
        _, a_left = fourier_series(pulse, T_P, M=7, N=N, midpoint=False)
        _, a_mid = fourier_series(pulse, T_P, M=7, N=N, midpoint=True)
        print(f"  N={N:5d}  left: {np.max(np.abs(a_left - ex)):.1e}   mid: {np.max(np.abs(a_mid - ex)):.1e}")

    Ns = [100, 1000, 10000]
    errs = []
    for N in Ns:
        kk, aa = fourier_series(pulse, T_P, M=7, N=N)
        errs.append(np.max(np.abs(aa - D * np.sinc(D * kk))))
    print("  error vs N:", ", ".join(f"N={n}: {e:.1e}" for n, e in zip(Ns, errs)))

    for N in [8, 16, 32, 64]:
        k, a_small = fourier_series(pulse, T_P, M=7, N=N)
        print(f"  N={N:2d}  a_7={a_small[-1].real:+.3f}  a_-1={a_small[k == -1][0].real:+.3f}  a_1={a_small[k == 1][0].real:+.3f}")

    k, a_small = fourier_series(pulse, T_P, M=7, N=8)
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    ax[0].loglog(Ns, errs, "o-")
    ax[0].set_xlabel("N"); ax[0].set_ylabel("max |error|"); ax[0].set_title("Exp 4-(b): error vs N")
    ax[1].stem(k, a_small.real, basefmt="k-", label="N = 8 (wrong)")
    ax[1].plot(k, D * np.sinc(D * k), "ro", mfc="none", ms=10, label="exact")
    ax[1].set_xlabel("k"); ax[1].legend(); ax[1].set_title("Exp 4-(c): N = 8 < 2M -> coefficients repeat")
    plt.tight_layout(); plt.savefig("fig4_limits.png", dpi=150); plt.close()
