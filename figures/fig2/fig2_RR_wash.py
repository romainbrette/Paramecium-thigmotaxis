'''
Proportion of attached cells vs. time after washing in control vs. 10 uM RR
'''
from figures.figures import *
import os
import pandas as pd

filename_RR = [os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/wash/count-replicate-4-wash.tsv'), # 5 s backgrounds
               os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/wash/count-replicate-3-wash.tsv')]
filename_control = [os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/wash/count-replicate-control-4-wash.tsv'),
                    os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/wash/count-replicate-control-3-wash.tsv')]

output_fig = os.path.expanduser('~/Downloads/fig2_RR_wash.pdf')

figsize = (2, 2)

# Read data
data_RR = [pd.read_csv(filename, sep='\t') for filename in filename_RR]
data_control = [pd.read_csv(filename, sep='\t') for filename in filename_control]

for df in data_RR+data_control:
    df['n'] = df['attached'] + df['swimming']
    n = df[df['t']<60*5]['swimming'].median()
    #print(n)
    df['attached_p'] = 1 - df['swimming']/n #df['n']

for RR, control in zip(data_RR, data_control):
    print('RR, n =', RR['n'].median())
    print('Control, n =', control['n'].median())

# Plot
fig, ax = plt.subplots(figsize=figsize)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

window_size = 60+1 # times 5 s = 5 min
for i in range(len(data_control)):
    if i ==1:
        color_control = 'k'
        color_RR = '#1b9e77'
    else:
        color_control = "#8C8C8C"
        color_RR = "#8FD19E"
    ax.plot(data_control[i]['t']/60., 100*data_control[i]['attached_p'].rolling(window=window_size, center=True).mean(), color_control)
    ax.plot(data_RR[i]['t']/60., 100*data_RR[i]['attached_p'].rolling(window=window_size, center=True).mean(), color=color_RR)

ax.set_xlabel('Time (min)')
ax.set_ylabel('Immobile cells (%)')
ax.set_xlim(0, 60)
ax.set_ylim(0, 100)
ax.set_xticks([0, 30, 60])

plt.tight_layout()
plt.savefig(output_fig)
plt.show()
