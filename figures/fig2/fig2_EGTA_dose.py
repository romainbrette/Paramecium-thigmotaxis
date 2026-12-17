'''
Dose-response curves for EGTA experiment.
Control, 0.32, 0.37, 0.42 mM.

TODO: better colors
'''
from figures.figures import *
import os
import pandas as pd

recordings = [[(0, '0.4 mM EGTA vs control/count2.tsv'),
               (1, '0.38 mM vs. 0.37 mM vs. 0.32 mM EGTA/count.tsv'),
               (2, '0.38 mM vs. 0.37 mM vs. 0.32 mM EGTA/count2.tsv')],
              [(0, 'replicates/1/count.tsv'),
               (1, 'replicates/1/count2.tsv'),
               (2, 'replicates/1/count3.tsv')],
              [(0, 'replicates/2/count.tsv'),
               (1, 'replicates/2/count2.tsv'),
               (2, 'replicates/2/count3.tsv')],
              [(0, 'replicates/3/count.tsv'),
               (1, 'replicates/3/count2.tsv'),
               (2, 'replicates/3/count3.tsv')],
              [(0, 'replicates/control-042/count.tsv'),
               (3, 'replicates/control-042/count2.tsv')]
              ]
recordings = [[(k, os.path.join(data_path, 'Dynamics/Log cells in culture medium plus EGTA/'+filename))
               for k, filename in r] for r in recordings]
output_fig = os.path.expanduser('~/Downloads/fig2_EGTA_dose.pdf')

figsize = (2, 2)

# Read data
def read_data(filename):
    df = pd.read_csv(filename, sep='\t')
    df = df[df['t']<60*60] # first hour
    n = df[df['t']<60]['swimming'].median()
    df['n'] = df['attached'] + df['swimming']
    df['attached_p'] = 1 - df['swimming']/n
    return df

data = [[(k, read_data(filename)) for k, filename in r] for r in recordings]

# Maximum proportion of attached cells
def max_attachment(data):
    # Maybe average first?
    n = data[data['t'] < 60]['swimming'].median()
    data['attached_p'] = 1 - data['swimming'] / n
    imax = data['attached_p'].idxmax()
    p = data.loc[imax, 'attached_p']
    #n = data.loc[imax, 'n']
    sd = (p*(1-p)/n)**.5 # standard error of the mean
    return p, n, sd

def late_attachment(data):
    # Maybe average first?
    n = data[data['t'] < 60]['swimming'].median()
    data['attached_p'] = 1 - data['swimming'] / n
    p = data[(data['t']>60*45) & (data['t']<60*60)]['attached_p'].mean()
    sd = (p*(1-p)/n)**.5 # standard error of the mean
    return p, n, sd

attachment = max_attachment

# Plot
fig, ax = plt.subplots(figsize=figsize)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

for i, r in enumerate(data):
    if i == 1:
        color = 'k'
    else:
        color = "#8C8C8C"
    k, df = zip(*r)
    y, yerr = [], []
    for dfk in df:
        p, n, sd = attachment(dfk)
        y.append(p*100)
        yerr.append(sd*100)
    ax.errorbar(k, y, yerr=yerr, marker="o", capsize=4, color=color)

ax.set_xlabel('EGTA (mM)')
ax.set_ylabel('Immobile cells (%)')
ax.set_ylim(0, 100)
ax.set_xticks([0, 1, 2, 3])
ax.set_xticklabels(['0', '0.32', '0.37', '0.42'])

plt.tight_layout()
plt.savefig(output_fig)
plt.show()
