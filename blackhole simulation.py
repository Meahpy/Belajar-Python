import numpy as np
import matplotlib.pyplot as plt

# --- Setup Resolusi & Ruang ---
N = 1000  # Resolusi, makin gede makin lambat tapi mulus
x = np.linspace(-10, 10, N)
y = np.linspace(-10, 10, N)
X, Y = np.meshgrid(x, y)
R = np.sqrt(X**2 + Y**2)

# --- Parameter Relativitas ---
Rs = 1.0  # Schwarzschild radius (Batas Event Horizon)
Re = 3.0  # Einstein radius (Kekuatan lensing/pembelokan cahaya)

# Menghindari pembagian dengan nol pas di titik tengah
R_safe = np.where(R == 0, 1e-10, R)

# Persamaan Lensa Gravitasi: Memetakan koordinat pengamat (R) ke sumber aslinya (R_src)
R_src = R_safe - (Re**2 / R_safe)

# Normalisasi koordinat X dan Y berdasarkan pergeseran jari-jari
scale = R_src / R_safe
X_src = X * scale
Y_src = Y * scale

# --- Bikin Background Checkerboard (Papan Catur) ---
check_size = 1.5
checkerboard = (np.floor(X_src / check_size) + np.floor(Y_src / check_size)) % 2

# --- Black Hole Shadow (Bayangan Hitam) ---
# Bayangan black hole yang terlihat pengamat BUKAN sebesar Rs, tapi lebih besar
shadow_radius = 2.598 * Rs 
checkerboard[R < shadow_radius] = -1 # Set nilai ke -1 biar diwarnai hitam pekat

# --- Rendering Visual ---
fig, ax = plt.subplots(figsize=(8, 8), facecolor='black')
# Pakai colormap 'afmhot' biar warnanya mirip gas panas, -1 diset warna hitam
cmap = plt.cm.afmhot
cmap.set_under('black')

ax.imshow(checkerboard, cmap=cmap, vmin=0, vmax=1, extent=[-10, 10, -10, 10])

# Kosmetik
ax.set_aspect('equal')
ax.axis('off')
plt.title("Gravitational Lensing & Black Hole Shadow", color='white', pad=20)
plt.tight_layout()
plt.show()