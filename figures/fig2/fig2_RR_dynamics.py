'''
Proportion of attached cells vs. time in control vs. 10 uM RR
'''
from figures.figures import *
import os
import pandas as pd

filename_RR = [os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count2.tsv'), # 10 s backgrounds
               os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count-replicate-2.tsv'), # 5 s backgrounds
               os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count-replicate-4.tsv'),
               os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count-replicate-3.tsv')]
filename_control = [os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count.tsv'), # 10 s backgrounds
                    os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count-replicate-control-2.tsv'),
                    os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count-replicate-control-4.tsv'),
                    os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count-replicate-control-3.tsv')]

output_fig = os.path.expanduser('~/Downloads/fig2_RR_1h.pdf')

figsize = (2, 2)

# Read data
data_RR = [pd.read_csv(filename, sep='\t') for filename in filename_RR]
data_control = [pd.read_csv(filename, sep='\t') for filename in filename_control]

for df in data_RR+data_control:
    df['n'] = df['attached'] + df['swimming']
    n = df[df['t']<60]['swimming'].median()
    #print(n)
    df['attached_p'] = 1 - df['swimming']/n # df['n']

for RR, control in zip(data_RR, data_control):
    print('RR, n =', RR['n'].median())
    print('Control, n =', control['n'].median())

# Plot
fig, ax = plt.subplots(figsize=figsize)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

window_size = [31, 61, 61, 61] # 5 min
for i in range(len(data_control)):
    if i ==3:
        color_control = 'k'
        color_RR = '#1b9e77'
    else:
        color_control = "#8C8C8C"
        color_RR = "#8FD19E"
    ax.plot(data_control[i]['t']/60., 100*data_control[i]['attached_p'].rolling(window=window_size[i], center=True).mean(), color_control)
    ax.plot(data_RR[i]['t']/60., 100*data_RR[i]['attached_p'].rolling(window=window_size[i], center=True).mean(), color=color_RR)

ax.set_xlabel('Time (min)')
ax.set_ylabel('Immobile cells (%)')
ax.set_xlim(0, 60)
ax.set_ylim(0, 100)
ax.set_xticks([0, 30, 60])

plt.tight_layout()
plt.savefig(output_fig)
plt.show()
