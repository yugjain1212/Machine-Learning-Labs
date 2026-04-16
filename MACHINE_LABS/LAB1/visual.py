from matplotlib import pyplot as plt
import pandas as pd

df = pd.read_csv('data.csv')

plt.plot(df['x'], df['y'])
plt.show()