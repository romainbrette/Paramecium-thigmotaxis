'''
Swimming speed in culture medium, distribution vs. t
'''
import os
from trajectories.magic_loading import *
from interface import *
import matplotlib.pyplot as plt
from figures.figures import *

filename = os.path.join(data_path, 'Dynamics/Log cells in culture medium/tracking_linked_with_features_20.0_fps_1_um.tsv')
output_fig = os.path.expanduser('~/Downloads/fig1_speed.pdf')

figsize = (4, 2)

# Read data
data = magic_load_trajectories(filename) # could be a simple read_csv
fps, _ = guess_fps_and_pixelsize(filename)
print('FPS =', fps, 'Hz')
dt = 1/fps

data['t'] = data['frame']*dt
data = data[(data['t']<7200) & (data['speed']/dt>50.) & (data['speed']/dt<2000.)] # 30 um/s
speed = np.asarray(data['speed'] / dt)
ok = np.isfinite(speed)
#speed = speed[ok]
t = data['t']/60
#t = t[ok]

bins = np.linspace(0, 2000, 100)

# Comptages pour chaque intervalle (demi-ouverts, sauf le dernier)
n_intervals = 8
counts = []
for i in range(n_intervals):
    t0, t1 = i/n_intervals * 120., (i+1)/n_intervals * 120.
    counts.append(np.histogram(speed[(t >= t0) & (t < t1)], bins=bins)[0])

fig, ax = plt.subplots(figsize=figsize)

scale = 1/max([c.max() for c in counts])
zoom = 1.5

for i, c in enumerate(counts):
    ax.stairs((i + c*scale*zoom)*120/n_intervals, bins, baseline=i*120/n_intervals, orientation='horizontal',
              fill=True, color='black')

ax.set_xticks([0, 30, 60, 90, 120])
for side in ('top', 'right'):
    ax.spines[side].set_visible(False)
ax.set_xlabel('Time (min)')
ax.set_ylabel('Speed ($\mu$m/s)')

plt.tight_layout()
plt.savefig(output_fig)
plt.show()
