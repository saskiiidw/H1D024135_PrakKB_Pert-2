import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['Sedang'] = fuzz.trimf(suhu.universe, [10, 20, 30])
suhu['Panas']  = fuzz.trimf(suhu.universe, [20, 40, 40])

kelembapan['Kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['Normal'] = fuzz.trimf(kelembapan.universe, [25, 50, 75])
kelembapan['Lembap'] = fuzz.trimf(kelembapan.universe, [50, 100, 100])

kecepatan['Lambat'] = fuzz.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['Sedang'] = fuzz.trimf(kecepatan.universe, [25, 50, 75])
kecepatan['Cepat']  = fuzz.trimf(kecepatan.universe, [50, 100, 100])

rule1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Kering'], kecepatan['Lambat'])
rule2 = ctrl.Rule(suhu['Sedang'] & kelembapan['Normal'], kecepatan['Sedang'])
rule3 = ctrl.Rule(suhu['Panas']  | kelembapan['Lembap'], kecepatan['Cepat'])

engine = ctrl.ControlSystem([rule1, rule2, rule3])
system = ctrl.ControlSystemSimulation(engine)

def kategori_kecepatan(nilai):
    if nilai <= 33:
        return "Lambat"
    elif nilai <= 66:
        return "Sedang"
    else:
        return "Cepat"

test_data = [
    (15, 30, "Sejuk & Kering"),
    (25, 50, "Hangat & Normal"),
    (35, 85, "Panas & Lembap"),
]

print("="*75)
print(f"{'Suhu':>6} {'Kelembapan':>12} {'Nilai':>10} {'Kategori':>12}  Keterangan")
print("="*75)

for s, k, ket in test_data:
    system.input['suhu'] = s
    system.input['kelembapan'] = k
    system.compute()

    hasil = system.output['kecepatan']
    kategori = kategori_kecepatan(hasil)

    print(f"{s:>5}°C {k:>10}% {hasil:>10.2f} {kategori:>12}  {ket}")

print("="*75)

suhu.view()
kelembapan.view()
kecepatan.view(sim=system)

plt.show()