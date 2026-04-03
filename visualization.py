"""
Animated visualization of momentum waves with neon styling and glow effects.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use("dark_background")

NEON_COLORS = ['cyan', 'magenta', 'lime']
GLOW_ALPHA = [0.2, 0.08, 0.04]
GLOW_WIDTHS = [6, 12, 20]


def animate_momentum_waves(price_df, momentum_df, windows, predictions):
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), gridspec_kw={'height_ratios': [3, 1]})
    fig.subplots_adjust(hspace=0.15)

    # Debug: print DataFrame head to check columns and values
    print("\n[DEBUG] momentum_df.head():\n", momentum_df.head())
    x = momentum_df['Datetime'] if 'Datetime' in momentum_df else np.arange(len(momentum_df))
    lines = []
    glow_lines = []
    offsets = np.linspace(-0.5, 0.5, len(windows))

    # Main momentum lines and glow
    for i, w in enumerate(windows):
        color = NEON_COLORS[i % len(NEON_COLORS)]
        # Glow layers
        gls = []
        for ga, gw in zip(GLOW_ALPHA, GLOW_WIDTHS):
            l, = ax1.plot([], [], color=color, alpha=ga, linewidth=gw, zorder=1)
            gls.append(l)
        glow_lines.append(gls)
        # Main line
        l, = ax1.plot([], [], color=color, linewidth=2.5, zorder=2, label=f"Momentum {w}")
        lines.append(l)

    # Price subplot
    price_line, = ax2.plot([], [], color='white', linewidth=1.5, label='Price')
    ax2.set_ylabel('Price')
    ax2.legend(loc='upper left')

    ax1.set_ylabel('Momentum')
    ax1.legend(loc='upper left')
    ax1.set_title('Crypto Momentum Wave Stack')

    def init():
        for l in lines:
            l.set_data([], [])
        for gls in glow_lines:
            for gl in gls:
                gl.set_data([], [])
        price_line.set_data([], [])
        return lines + [price_line] + [gl for gls in glow_lines for gl in gls]

    def animate(frame):
        # Animate up to current frame
        for i, w in enumerate(windows):
            # Use smoothed if available and not all NaN, else fallback to raw momentum
            col_smoothed = f'smoothed_{w}'
            col_raw = f'momentum_{w}'
            if col_smoothed in momentum_df and not momentum_df[col_smoothed].isna().all():
                y = momentum_df[col_smoothed].values[:frame] + offsets[i]
            elif col_raw in momentum_df and not momentum_df[col_raw].isna().all():
                y = momentum_df[col_raw].values[:frame] + offsets[i]
            else:
                y = np.zeros(frame) + offsets[i]
            color = NEON_COLORS[i % len(NEON_COLORS)]
            # Color intensity by momentum strength
            if y.size == 0:
                norm = np.array([1.0])
            else:
                abs_y = np.abs(y)
                if np.all(np.isnan(abs_y)):
                    max_abs = 1.0
                else:
                    max_abs = np.nanmax(abs_y)
                norm = np.clip(abs_y / (max_abs + 1e-6), 0.2, 1.0) if max_abs > 0 else np.ones_like(y)
            lines[i].set_data(x[:frame], y)
            lines[i].set_color(color)
            # Ensure alpha is a valid float in [0,1]
            alpha_val = float(norm[-1]) if len(norm) and not np.isnan(norm[-1]) else 1.0
            alpha_val = min(max(alpha_val, 0.0), 1.0)
            lines[i].set_alpha(alpha_val)
            # Glow
            for j, gl in enumerate(glow_lines[i]):
                gl.set_data(x[:frame], y)
                
                gl.set_color(color)
                gl_alpha = GLOW_ALPHA[j] * alpha_val
                gl_alpha = min(max(gl_alpha, 0.0), 1.0)
                gl.set_alpha(gl_alpha)
        # Price
        price_line.set_data(price_df['Datetime'][:frame], price_df['price'][:frame])
        # --- FIX: Autoscale axes to fit data ---
        ax1.relim(); ax1.autoscale_view()
        ax2.relim(); ax2.autoscale_view()
        return lines + [price_line] + [gl for gls in glow_lines for gl in gls]

    ani = FuncAnimation(fig, animate, frames=len(momentum_df), init_func=init,
                        interval=30, blit=True, repeat=True)
    plt.show()
