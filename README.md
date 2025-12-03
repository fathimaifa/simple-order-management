# 📦 Order Management System (OOP Python)

Program ini merupakan implementasi konsep **Object-Oriented Programming (OOP)** dalam pengelolaan pesanan (*Order Management*). Sistem mampu menambah pesanan, menampilkan seluruh pesanan yang tersimpan, serta menghitung total pendapatan dan total pajak.

---

## 🚀 Tujuan Program

- Mengelola data pesanan secara terstruktur
- Menerapkan konsep OOP dasar:
  - Class
  - Object
  - Attribute
  - Method
  - Encapsulation
  - Modular Programming

---

## 🧱 Struktur Project

📁 project-folder
├─ 📝 order.py
├─ 📝 order_processor.py
└─ 📝 main.py


---

## 📌 Class Design

### 🧩 Class: Order

| Attribute | Tipe | Deskripsi |
|----------|------|------------|
| order_id | str | Kode pesanan |
| customer_name | str | Nama pelanggan |
| order_date | str | Tanggal pesanan |
| total_amount | float | Jumlah pembayaran |

**Method:**
| Method | Deskripsi |
|--------|----------|
| `calculate_tax(tax_rate)` | Menghitung pajak dari total_amount |
| `display_order()` | Menampilkan detail pesanan |

---

### 🧩 Class: OrderProcessor

| Attribute | Tipe | Deskripsi |
|----------|------|----------|
| orders | List[Order] | Menyimpan banyak objek Order |

**Method:**
| Method | Deskripsi |
|--------|----------|
| `add_order(order: Order)` | Tambahkan pesanan ke dalam list |
| `calculate_total_revenue()` | Hitung total pendapatan |
| `calculate_total_tax(tax_rate)` | Hitung total pajak semua pesanan |
| `display_orders()` | Menampilkan seluruh pesanan |

---

## 📌 Alur Program

1️⃣ User membuat beberapa objek `Order`  
2️⃣ Objek `Order` ditambahkan ke `OrderProcessor`  
3️⃣ Semua pesanan ditampilkan  
4️⃣ Sistem menghitung total pendapatan  
5️⃣ Sistem menghitung total pajak  

Flowchart singkat:
Order → Add to Processor → Display Orders → Calculate → Output

## ✨ Dibuat oleh
Fathima U  