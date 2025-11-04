# 🖼️ Image Steganography using LSB Algorithm & Secure File Hiding  
<img width="1024" height="1024" alt="Gemini_Generated_Image_6o06iq6o06iq6o06" src="https://github.com/user-attachments/assets/4eef95c2-f224-4611-8adc-66e1548dbb27" />


[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)  
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)  
[![GitHub Issues](https://img.shields.io/github/issues/ecando1-9/STEGNOGRAPHY-USING-LSB)](https://github.com/ecando1-9/STEGNOGRAPHY-USING-LSB/issues)  
[![GitHub Stars](https://img.shields.io/github/stars/ecando1-9/STEGNOGRAPHY-USING-LSB)](https://github.com/ecando1-9/STEGNOGRAPHY-USING-LSB/stargazers)  

---

## 📌 Project Overview  
This project implements **Image Steganography using the Least Significant Bit (LSB) Algorithm**, allowing **secure file hiding inside images**.  
The application provides:  
- A **user-friendly GUI** for encoding and decoding.  
- **Secure embedding** of files inside images.  
- **Minimal distortion** of image quality.  
- Support for **.exe build** for easy execution without Python.  

---

## 🚀 Features  
✔️ Hide any file (text, image, pdf, etc.) inside a cover image.  
✔️ Extract hidden files from stego-images.  
✔️ Lightweight and **easy-to-use interface**.  
✔️ Built with **Python & OpenCV**.  
✔️ Packaged as an **EXE file** using PyInstaller.  

---

## 📂 Project Structure  

```

📁 STEGNOGRAPHY-USING-LSB
┣ 📜 main.py              # Main application script
┣ 📜 hidden\_files\_db.json # Stores references of hidden files
┣ 📜 project\_info.html    # Project details page
┣ 📜 reference file.txt   # Reference documentation
┣ 📜 requirements.txt     # Python dependencies
┣ 📁 screenshots          # Project screenshots
┣ 📁 **pycache**          # Cache files
┣ 📜 README.md            # Project documentation
┗ 📜 LICENSE              # License file

````

---

## 🖥️ Installation  

### Prerequisites  
- Python 3.10+  
- pip (Python package manager)  

### Install dependencies  
```bash
pip install -r requirements.txt
````

### Run the application

```bash
python main.py
```

---

## 📦 Build EXE (Optional)

You can convert the project into a standalone `.exe` file:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=company_logo.ico main.py
```

The generated **.exe** will be available inside the `dist/` folder.

---

## 📸 Screenshots

### 🔹 Encoding Process
<img width="471" height="252" alt="Screenshot 2025-08-05 214342" src="https://github.com/user-attachments/assets/84f1914d-c30e-47ca-baac-8c3f54344541" />


### 🔹 Decoding Process
<img width="864" height="378" alt="Screenshot 2025-08-10 192056" src="https://github.com/user-attachments/assets/c3b650ce-77e1-422a-96cd-755f294b123f" />


### 🔹 File Successfully Hidden
<img width="855" height="410" alt="Screenshot 2025-08-10 192114" src="https://github.com/user-attachments/assets/75ec4483-66c8-470b-90c4-749f377c5cf7" />


### 🔹 File Extraction

<img width="889" height="478" alt="Screenshot 2025-09-04 131857" src="https://github.com/user-attachments/assets/787e880a-6b84-4f04-86b1-307917dfc555" />

---

## 📊 Results

* Successfully embedded files without noticeable image distortion.
* Verified accuracy of extraction with different file types.
* Achieved lightweight performance with minimal memory usage.

---

## 🔮 Future Scope

* Integration with **cryptographic algorithms** for double security.
* Support for **video and audio steganography**.
* Web-based or mobile application version.
* AI-powered steganalysis resistance.

---

## 📖 References

* Niel F. Johnson & Sushil Jajodia, "Exploring Steganography: Seeing the Unseen".
* Katzenbeisser & Petitcolas, *Information Hiding Techniques for Steganography and Digital Watermarking*.
* Research papers (2020–2024) on LSB-based steganography.

---

## 👨‍💻 Author

**Neeluru Yuvakiran Reddy**
🎓 CSE-Cybersecurity Student | MITS
💡 Passionate about Cybersecurity, Steganography & Secure Communications

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature-name`)
3. Commit changes (`git commit -m "Added new feature"`)
4. Push to branch (`git push origin feature-name`)
5. Open a Pull Request

---

## 📜 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

```

---

⚡ Now you can copy-paste this **README.md** directly into your repo.  
Do you also want me to **create a release description & tag text** for GitHub (like `v1.0.0` with highlights)?
```
