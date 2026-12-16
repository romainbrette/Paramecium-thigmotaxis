'''
Proportion of swimming cells in filtered vs. unfiltered medium.
'''
from figures.figures import *
import os
import pandas as pd

filename_filtered = os.path.join(data_path, 'Dynamics/Log cells in filtered medium/count-replicate2.tsv') # 5 s backgrounds
filename_control = os.path.join(data_path, 'Dynamics/Log cells in filtered medium/count-replicate2-control.tsv') # matched control
filename_filtered2 = os.path.join(data_path, 'Dynamics/Log cells in filtered medium/count-replicate.tsv')
filename_filtered3 = os.path.join(data_path, 'Dynamics/Log cells in filtered medium/count.tsv')
filename_control2 = os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count.tsv') # 10 s backgrounds
filename_control3 = os.path.join(data_path, 'Dynamics/Log cells in culture medium plus EGTA/0.4 mM EGTA vs control/count2.tsv') # 5 s backgrounds

output_fig = os.path.expanduser('~/Downloads/fig1_filtered_dynamics.pdf')

figsize = (2, 2)

# Read data
control = pd.read_csv(filename_control, sep='\t')
control2 = pd.read_csv(filename_control2, sep='\t')
control3 = pd.read_csv(filename_control3, sep='\t')
filtered = pd.read_csv(filename_filtered, sep='\t')
filtered2 = pd.read_csv(filename_filtered2, sep='\t')
filtered3 = pd.read_csv(filename_filtered3, sep='\t')

for df in [control, control2, control3, filtered, filtered2, filtered3]:
    df['n'] = df['attached'] + df['swimming']
    df['attached_p'] = df['attached']/df['n']

# Plot
fig, ax = plt.subplots(figsize=figsize)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

window_size = 60+1 # times 5 s = 5 min
window_size2 = 30+1 # times 10 s = 5 min
ax.plot(control2['t']/60., 100*control2['attached_p'].rolling(window=window_size2, center=True).mean(), "#8C8C8C")
ax.plot(control3['t']/60., 100*control3['attached_p'].rolling(window=window_size, center=True).mean(), "#8C8C8C")
ax.plot(control['t']/60., 100*control['attached_p'].rolling(window=window_size, center=True).mean(), 'k')
ax.plot(filtered2['t']/60., 100*filtered2['attached_p'].rolling(window=window_size, center=True).mean(), color="#8FD19E")
ax.plot(filtered3['t']/60., 100*filtered3['attached_p'].rolling(window=window_size, center=True).mean(), color="#8FD19E")
ax.plot(filtered['t']/60., 100*filtered['attached_p'].rolling(window=window_size, center=True).mean(), color='#1b9e77')

ax.set_xlabel('Time (min)')
ax.set_xticks([0, 30, 60])
ax.set_ylabel('Immobile cells (%)')
ax.set_xlim(0, 60)
ax.set_ylim(0, 110)
ax.set_xticks([0, 30, 60])

plt.tight_layout()
plt.savefig(output_fig)
plt.show()
