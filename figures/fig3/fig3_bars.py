'''
Maximum attachment in log. vs. stationary, glass vs. Petri.
Compared with bacterized and filtered medium.
'''
from figures.figures import *
import os
import pandas as pd

filename_log_glass = os.path.join(data_path, 'Dynamics/Ca-K solution - glass - log/count.tsv')
filename_log_glass2 = os.path.join(data_path, 'Dynamics/Log cells in Ca-K-Na solution/count.tsv') # control of the Na+ experiment
filename_stat_glass = os.path.join(data_path, 'Dynamics/Ca-K solution - glass - stationary/count.tsv')
filename_log_Petri = os.path.join(data_path, 'Dynamics/Ca-K solution - Petri dish - log/count.tsv')
filename_log_Petri2 = os.path.join(data_path, 'Dynamics/Ca-K solution - Petri dish - log/count-replicate.tsv')
filename_stat_Petri = os.path.join(data_path, 'Dynamics/Ca-K solution - Petri dish - stationary/count.tsv')
filename_stat_Petri2 = os.path.join(data_path, 'Dynamics/Ca-K solution - Petri dish - stationary/count-replicate.tsv')

filename_filtered = os.path.join(data_path, 'Dynamics/Log cells in filtered medium/count.tsv') # on Petri dish
filename_filtered2 = os.path.join(data_path, 'Dynamics/Log cells in filtered medium/count-replicate.tsv')
filename_filtered3 = os.path.join(data_path, 'Dynamics/Log cells in filtered medium/count-replicate2.tsv')

filename_culture = os.path.join(data_path, 'Dynamics/Log cells in culture medium/count.tsv')
filename_culture_Petri = os.path.join(data_path, 'Dynamics/Log cells in culture medium plus RR/count.tsv')
filename_culture_Petri2 = os.path.join(data_path, 'Dynamics/Log cells in culture medium plus EGTA/0.4 mM EGTA vs control/count2.tsv')

output_fig = os.path.expanduser('~/Downloads/fig3_bars.pdf')

figsize = (2, 2)

# Read data
log_glass = pd.read_csv(filename_log_glass, sep='\t')
log_glass2 = pd.read_csv(filename_log_glass2, sep='\t')
stat_glass = pd.read_csv(filename_stat_glass, sep='\t')
log_Petri = pd.read_csv(filename_log_Petri, sep='\t')
log_Petri2 = pd.read_csv(filename_log_Petri2, sep='\t')
stat_Petri = pd.read_csv(filename_stat_Petri, sep='\t')
stat_Petri2 = pd.read_csv(filename_stat_Petri2, sep='\t')
filtered = pd.read_csv(filename_filtered, sep='\t')
filtered2 = pd.read_csv(filename_filtered2, sep='\t')
filtered3 = pd.read_csv(filename_filtered3, sep='\t')
culture = pd.read_csv(filename_culture, sep='\t')
culture_Petri = pd.read_csv(filename_culture_Petri, sep='\t')
culture_Petri2 = pd.read_csv(filename_culture_Petri2, sep='\t')

# 5 min rolling average
dt_Petri = 300/22.
window_size_Petri = int(300/dt_Petri)+1 # 5 min
window_size_glass = 30+1 # times 10 s = 5 min

for var in ('attached', 'swimming'):
    log_glass[var] = log_glass[var].rolling(window=window_size_glass, center=True).mean()
    log_glass2[var] = log_glass2[var].rolling(window=window_size_glass, center=True).mean()
    stat_glass[var] = stat_glass[var].rolling(window=window_size_glass, center=True).mean()
    log_Petri[var] = log_Petri[var].rolling(window=window_size_Petri, center=True).mean()
    log_Petri2[var] = log_Petri2[var].rolling(window=window_size_Petri, center=True).mean()
    stat_Petri[var] = stat_Petri[var].rolling(window=window_size_Petri, center=True).mean()
    stat_Petri2[var] = stat_Petri2[var].rolling(window=window_size_Petri, center=True).mean()
    filtered[var] = filtered[var].rolling(window=window_size_Petri, center=True).mean()
    filtered2[var] = filtered2[var].rolling(window=window_size_Petri, center=True).mean()
    filtered3[var] = filtered3[var].rolling(window=window_size_Petri, center=True).mean()
    culture[var] = culture[var].rolling(window=window_size_Petri, center=True).mean()
    culture_Petri[var] = culture_Petri[var].rolling(window=window_size_Petri, center=True).mean()
    culture_Petri2[var] = culture_Petri2[var].rolling(window=window_size_Petri, center=True).mean()

# Maximum proportion of attached cells
def max_attachment(data):
    data = data[(data['t']>0*60) & (data['t']<60*60)]
    data['n'] = data['attached'] + data['swimming']
    data['attached_p'] = data['attached']/data['n']
    imax_p = data['attached_p'].idxmax()
    max_p = data.loc[imax_p, 'attached_p']
    n = data.loc[imax_p, 'n']
    print('n =', n)
    return max_p, n

# Proportion of attached cells between 30 and 60 min
def mean_attachment(data):
    data = data[(data['t']>30*60) & (data['t']<60*60)]
    data['n'] = data['attached'] + data['swimming']
    data['attached_p'] = data['attached']/data['n']
    return data['attached_p'].mean(), data['n'].mean()

#max_attachment = mean_attachment

# Plot
fig, ax = plt.subplots(figsize=figsize)

colors = [
    "#222222",  # black = stat on glass
    "#8C8C8C",  # grey = stat on Petri
    "#1F5FA8",  # blue = log on glass
    "#8DB8E8",  # lighter blue = log on Petri
    "#2E8B57",  # green
    "#8FD19E",  # lighter green
]

bars_proportions(ax, (1, *max_attachment(log_glass), colors[2]),
                     (2, *max_attachment(log_glass2), colors[2]),
                     (3, *max_attachment(log_Petri), colors[3]),
                     (4, *max_attachment(log_Petri2), colors[3]),
                     (5, *max_attachment(stat_glass), colors[0]),
                     (6, *max_attachment(stat_Petri), colors[1]),
                     (7, *max_attachment(stat_Petri2), colors[1]),
                     (9, *max_attachment(filtered), colors[3]), # Petri
                     (10, *max_attachment(filtered2), colors[3]), # Petri
                     (11, *max_attachment(filtered3), colors[3]), # Petri
                     (13, *max_attachment(culture), colors[2]), # Glass
                     (14, *max_attachment(culture_Petri), colors[3]),
                     (15, *max_attachment(culture_Petri2), colors[3]),
                     )

ax.set_xlabel(' ')
ax.set_ylabel('Immobile cells (%)')
ax.set_ylim(0, 110)
ax.set_xticks([])

plt.tight_layout()
plt.savefig(output_fig)
plt.show()
