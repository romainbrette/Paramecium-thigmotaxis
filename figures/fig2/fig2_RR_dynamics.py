'''
Proportion of attached cells vs. time in control vs. 10 uM RR
'''
from figures.figures import *
import os
import pandas as pd

filename_RR = os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count2.tsv')
filename_control = os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count.tsv')
filename_RR2 = os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count-replicate.tsv')
filename_control2 = os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count-replicate-control.tsv')

output_fig = os.path.expanduser('~/Downloads/fig2_RR_1h.pdf')

figsize = (2, 2)

# Read data
data_RR = pd.read_csv(filename_RR, sep='\t')
data_control = pd.read_csv(filename_control, sep='\t')
data_RR2 = pd.read_csv(filename_RR2, sep='\t')
data_control2 = pd.read_csv(filename_control2, sep='\t')

for df in (data_RR, data_RR2, data_control, data_control2):
    df['n'] = df['attached'] + df['swimming']
    df['attached_p'] = df['attached']/df['n']

for RR, control in ((data_RR, data_control), (data_RR2, data_control2)):
    print('RR, n =', RR['n'].median())
    print('Control, n =', control['n'].median())

# Plot
fig, ax = plt.subplots(figsize=figsize)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

window_size = 30+1 # times 10 s = 5 min
ax.plot(data_control['t']/60., 100*data_control['attached_p'].rolling(window=window_size, center=True).mean(), 'k')
ax.plot(data_control2['t']/60., 100*data_control2['attached_p'].rolling(window=window_size, center=True).mean(), "#8C8C8C")
ax.plot(data_RR['t']/60., 100*data_RR['attached_p'].rolling(window=window_size, center=True).mean(), color='#1b9e77')
ax.plot(data_RR2['t']/60., 100*data_RR2['attached_p'].rolling(window=window_size, center=True).mean(), color="#8FD19E")

ax.set_xlabel('Time (min)')
ax.set_ylabel('Immobile cells (%)')
ax.set_xlim(0, 60)
ax.set_ylim(0, 100)
ax.set_xticks([0, 30, 60])

plt.tight_layout()
plt.savefig(output_fig)
plt.show()
