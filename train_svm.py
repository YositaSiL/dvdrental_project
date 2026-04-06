import pandas as pd
from sklearn.svm import SVC
import joblib

# 1. Baca data
df = pd.read_csv('dvd_data.csv')

# 2. Ubah Genre (Teks) ke Angka
genre_mapping = {'Action': 0, 'Comedy': 1, 'Drama': 2}
df['genre_n'] = df['genre'].map(genre_mapping)

# 3. Tentukan Fitur (X) dan Target (y)
X = df[['genre_n', 'release_year']]
y = df['is_popular']

# 4. Latih Model SVM (Kernel Linear)
model = SVC(kernel='linear')
model.fit(X.values, y)

# 5. Simpan Model ke folder dvdrental_prediction
joblib.dump(model, 'dvdrental_prediction/svm_model.sav')
print("Sukses! Model SVM telah disimpan sebagai svm_model.sav")