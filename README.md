# ⚡ Kalkulator Konsumsi Listrik & Efisiensi Alat Elektronik

Program berbasis Python untuk menghitung konsumsi energi listrik, estimasi biaya penggunaan, serta mengevaluasi efisiensi alat elektronik berdasarkan parameter suhu dan karakteristik perpindahan panas.

Project ini dibuat sebagai implementasi konsep dasar pemrograman Python dan penerapan prinsip fisika dalam kehidupan sehari-hari.

## 🎯 Project Overview

Penggunaan alat elektronik sehari-hari berkontribusi terhadap konsumsi energi listrik. Program ini dikembangkan untuk membantu pengguna memperkirakan konsumsi listrik bulanan dan mengevaluasi kondisi efisiensi alat elektronik.

## ✨ Features

- **Electricity Consumption Calculator:** Menghitung konsumsi listrik bulanan dalam kWh.
- **Electricity Cost Estimation:** Memperkirakan biaya listrik berdasarkan tarif per kWh.
- **AC Efficiency Evaluation:** Mengevaluasi performa AC berdasarkan perbedaan suhu ruangan dan suhu yang diatur melalui remote.
- **Heat Loss Estimation:** Mengestimasi panas yang dilepaskan alat elektronik melalui konveksi dan radiasi.
- **Efficiency Classification:** Mengelompokkan hasil efisiensi ke dalam empat kategori:
  - 🟢 Green – Efficient
  - 🟡 Yellow – Moderately Efficient
  - 🟠 Orange – Less Efficient
  - 🔴 Red – Inefficient
- **Energy-Saving Recommendations:** Memberikan saran berdasarkan hasil evaluasi.
- **Usage Summary:** Menampilkan total konsumsi listrik, estimasi biaya, dan alat dengan konsumsi energi terbesar.

## 🛠️ Technologies & Concepts

**Programming Language:** Python

**Python Concepts:**
- Input and Output
- Conditional Statements (`if`, `elif`, `else`)
- Loops (`for`, `while`)
- Lists
- Functions and Subprograms
- Basic Mathematical Operations

**Physics Concepts:**
- Electrical Energy Consumption
- Heat Transfer by Convection
- Thermal Radiation
- Stefan-Boltzmann Law
- Energy Efficiency Estimation

## 🚀 How to Run

1. Make sure Python is installed on your computer.
2. Clone this repository:

   ```bash
   git clone https://github.com/hanggaamh/Kalkulator-Emisi.git
   ```

3. Open the project folder:

   ```bash
   cd Kalkulator-Emisi
   ```

4. Run the program:

   ```bash
   python kalkulator_emisi.py
   ```

## 📊 How It Works

The program allows users to select an electronic device and enter its operating parameters, including:

- Power consumption (Watt)
- Daily operating hours
- Monthly operating days
- Number of devices

The program then calculates:

**1. Monthly Electricity Consumption**

   `Energy (kWh) = Power (W) × Hours × Days × Quantity / 1000`

**2. Estimated Electricity Cost**

   `Cost = Energy Consumption × Electricity Tariff`

**3. Efficiency Evaluation**

The efficiency evaluation uses different approaches depending on the selected device:
- AC: Based on the difference between actual room temperature and remote temperature setting.
- Non-AC devices: Based on estimated heat transfer through convection and thermal radiation.

## ⚠️ Notes & Limitations

- Electricity tariffs are entered manually by the user.
- AC efficiency scores are simplified indicators based on temperature differences, not standardized COP or EER measurements.
- Non-AC efficiency scores are estimations based on surface temperature and simplified heat-transfer calculations.
- The estimated efficiency scores should not be interpreted as certified energy-efficiency ratings.

## 👨‍💻 Author

**Hangga Arya Malik Himawan**

Institut Teknologi Bandung (ITB)

Faculty of Mechanical and Aerospace Engineering (FTMD)

---

*Developed as a Python programming and applied physics project.*
