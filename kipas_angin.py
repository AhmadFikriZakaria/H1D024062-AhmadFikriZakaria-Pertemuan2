import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# 1. Deklarasi Variabel
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')            
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan') 
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')   

# 2. Pembuatan Himpunan Fuzzy
# Himpunan Suhu
suhu['dingin'] = fuzz.trapmf(suhu.universe, [0, 0, 15, 25])
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trapmf(suhu.universe, [25, 35, 40, 40])

# Himpunan Kelembapan
kelembapan['kering'] = fuzz.trapmf(kelembapan.universe, [0, 0, 30, 50])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['lembap'] = fuzz.trapmf(kelembapan.universe, [50, 70, 100, 100])

# Himpunan Kecepatan Kipas
kecepatan['pelan'] = fuzz.trapmf(kecepatan.universe, [0, 0, 30, 50])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['cepat'] = fuzz.trapmf(kecepatan.universe, [50, 70, 100, 100])

# 3. Aturan Fuzzy / Rules (Minimal 3 Aturan)
rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['lembap'], kecepatan['pelan'])
rule2 = ctrl.Rule(suhu['normal'] & kelembapan['sedang'], kecepatan['sedang'])
rule3 = ctrl.Rule(suhu['panas'] & kelembapan['kering'], kecepatan['cepat'])
rule4 = ctrl.Rule(suhu['panas'] & kelembapan['lembap'], kecepatan['sedang'])

# 4. Inferensi dan Simulasi
kipas_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4])
simulasi_kipas = ctrl.ControlSystemSimulation(kipas_ctrl)

# 5. Pengujian (Input Data)
simulasi_kipas.input['suhu'] = 32
simulasi_kipas.input['kelembapan'] = 40

simulasi_kipas.compute()

# Tampilkan Hasil
print(f"--- HASIL PENGUJIAN LOGIKA FUZZY ---")
print(f"Suhu Lingkungan       : 32 °C")
print(f"Kelembapan Lingkungan : 40 %")
print(f"Rekomendasi Kecepatan : {simulasi_kipas.output['kecepatan']:.2f}")

# Tampilkan Grafik
kecepatan.view(sim=simulasi_kipas)
plt.show()