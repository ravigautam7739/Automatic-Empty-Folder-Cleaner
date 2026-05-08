# 🗑️ Automatic Empty Folder Cleaner (Python Automation)

A Python-based automation tool that scans directories and automatically removes **empty folders** from your system.

This project helps keep your storage clean and organized by deleting unused empty directories.

---

# 🚀 Features

✔ Recursively scans folders
✔ Detects empty directories automatically
✔ Deletes unused empty folders
✔ Handles permission issues safely
✔ Lightweight and fast

---

# 🛠 Technologies Used

* Python
* OS module
* Stat module

---

# 📂 Project Structure

```id="cln1"
automatic-empty-folder-cleaner
│
├── main.py
└── README.md
```

👉 Rename your file to **main.py** for clean structure.

---

# ⚙️ Setup

1️⃣ Install Python 3.x

2️⃣ Update folder path in code:

```python id="cln2"
folder_path = "C:/Users/ravir/Downloads/test"
```

Set this to the folder you want to clean.

---

# ▶️ How to Run

```bash id="cln3"
git clone https://github.com/ravigautam7739/automatic-empty-folder-cleaner.git
cd automatic-empty-folder-cleaner
python main.py
```

---

# 🧠 How It Works

1. Program scans all folders recursively
2. Checks whether folders are empty
3. If folder is empty:

   * It gets deleted automatically

### 📌 Permission Handling

* If folder is in use or restricted:

  * Script safely skips it

---

# 💻 Example Output

```id="cln4"
Deleted: C:/Users/ravir/Downloads/test/old_folder

Deleted: C:/Users/ravir/Downloads/test/temp

Cleanup done!
```

---

# 🎯 Use Cases

* Storage cleanup
* Folder organization
* Remove junk directories
* Automation tasks
* Productivity tools

---

# ⚠️ Notes

* Only deletes EMPTY folders
* Non-empty folders remain safe
* Verify folder path before running
* Backup important directories if needed

---

# 🔮 Future Improvements

* GUI interface
* Delete empty files too
* Scheduled automatic cleanup
* Log file generation
* Selective folder exclusions

---

# ⭐ Support

If you found this project useful, give it a **star ⭐**.

---

# 📱 Follow for More Projects

I regularly share **Python, AI, and automation projects**.

Stay tuned 🚀
