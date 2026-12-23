
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import ellipk

M87_UAS = 3.8          # GM/(c^2 D) for M87*, micro-arcsec (approximate)


def critical_curve(a, inclination_deg, n=20000):
    """Screen coordinates (alpha, beta) and gamma along the curve."""
    a = max(a, 1e-3)                        # avoid 0/0 for Schwarzschild
    i = np.radians(inclination_deg)
    r_lo, r_hi = (2 * (1 + np.cos(2 / 3 * np.arccos(s * a))) for s in (-1, 1))
    r = np.linspace(r_lo, r_hi, n)
    xi = (r**2 * (3 - r) - a**2 * (r + 1)) / (a * (r - 1))
    eta = r**3 * (4 * a**2 - r * (r - 3)**2) / (a**2 * (r - 1)**2)
    beta2 = eta + (a * np.cos(i))**2 - (xi / np.tan(i))**2
    keep = beta2 >= 0
    r, xi, eta, beta = r[keep], xi[keep], eta[keep], np.sqrt(beta2[keep])
    alpha = -xi / np.sin(i)

    delta = r**2 - 2 * r + a**2
    d_th = 0.5 * (1 - (eta + xi**2) / a**2)
    root = np.sqrt(d_th**2 + eta / a**2)
    u_plus, u_minus = d_th + root, d_th - root
    gamma = (4 / (a * np.sqrt(-u_minus))
             * np.sqrt(r**2 - r * delta / (r - 1)**2) * ellipk(u_plus / u_minus))
    return alpha, beta, gamma


def shape(alpha, beta):
    width = alpha.max() - alpha.min()
    height = 2 * beta.max()
    centre = (alpha.max() + alpha.min()) / 2
    return width, height, centre


def main():
    fig, ax = plt.subplots(1, 3, figsize=(17, 5))
    print(f"{'spin':>5s}{'incl':>6s}{'width':>8s}{'height':>8s}{'shift':>7s}"
          f"{'M87* uas':>10s}{'gamma range':>15s}")
    for col, inc in enumerate((17, 90)):
        for a in (0.0, 0.5, 0.94, 0.998):
            al, be, g = critical_curve(a, inc)
            w, h, c = shape(al, be)
            print(f"{a:5.3f}{inc:6d}{w:8.3f}{h:8.3f}{c:7.3f}"
                  f"{(w + h) / 2 * M87_UAS:10.2f}{g.min():8.2f} - {g.max():4.2f}")
            line, = ax[col].plot(al, be, label=f"a = {a}")
            ax[col].plot(al, -be, color=line.get_color())
            if inc == 17:
                ax[2].plot(np.degrees(np.arctan2(be, al - c)), np.exp(-g),
                           label=f"a = {a}")
        ax[col].set(title=f"Shadow edge, inclination {inc}°", aspect="equal",
                    xlabel="α (M)", ylabel="β (M)")
        ax[col].legend()
    ax[2].set(title="Subring demagnification (17°)", xlabel="Screen angle (°)",
              ylabel="exp(-γ)")
    ax[2].legend()
    fig.tight_layout()
    fig.savefig("kerr_shadows.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
