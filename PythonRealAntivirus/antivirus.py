import os
import hashlib
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

def calculate_md5(file_path):
    try:
        with open(file_path, "rb") as f:
            bytes_data = f.read()
            return hashlib.md5(bytes_data).hexdigest()
    except Exception as e:
        print(f"Error scanning {file_path}: {e}")
        return None

def load_signatures():
    # In a real antivirus, this would come from a database
    # Here, we simulate with known test hashes
    return {
        "44d88612fea8a8f36de82e1278abb02f",  # EICAR test virus string
        "098f6bcd4621d373cade4e832627b4f6",  # 'test' string hash
        "5d41402abc4b2a76b9719d911017c592"   # 'hello' string hash
    }

class AntivirusScanner:
    def __init__(self):
        self.signatures = load_signatures()

    def scan_file(self, file_path):
        file_hash = calculate_md5(file_path)
        if file_hash in self.signatures:
            return True  # infected
        return False  # clean

    def scan_folder(self, folder_path, progress_callback=None):
        infected_files = []
        all_files = []

        for root, _, files in os.walk(folder_path):
            for file in files:
                all_files.append(os.path.join(root, file))

        total_files = len(all_files)
        for i, file_path in enumerate(all_files):
            infected = self.scan_file(file_path)
            if infected:
                infected_files.append(file_path)

            if progress_callback:
                progress_callback(int((i + 1) / total_files * 100))

        return infected_files

class AntivirusGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Real Antivirus")
        self.root.geometry("600x400")
        self.root.resizable(False, False)

        self.scanner = AntivirusScanner()

        # Title Label
        tk.Label(root, text="🛡 Python Real Antivirus", font=("Arial", 18, "bold")).pack(pady=10)

        # Folder Selection
        tk.Button(root, text="Select Folder to Scan", command=self.select_folder,
                  font=("Arial", 12), bg="#0078D7", fg="white").pack(pady=10)

        # Progress Bar
        self.progress = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
        self.progress.pack(pady=10)

        # Results Box
        self.result_text = tk.Text(root, height=10, width=65, state='disabled')
        self.result_text.pack(pady=10)

        # Exit Button
        tk.Button(root, text="Exit", command=root.quit,
                  font=("Arial", 12), bg="gray", fg="white").pack(pady=10)

    def select_folder(self):
        folder_path = filedialog.askdirectory()
        if folder_path:
            self.start_scan(folder_path)

    def start_scan(self, folder_path):
        self.result_text.config(state='normal')
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, f"Scanning Folder: {folder_path}\n\n")
        self.result_text.config(state='disabled')
        self.root.update()

        infected_files = self.scanner.scan_folder(folder_path, self.update_progress)

        self.progress["value"] = 100
        self.result_text.config(state='normal')
        if infected_files:
            self.result_text.insert(tk.END, "⚠ Infected Files Found:\n")
            for file in infected_files:
                self.result_text.insert(tk.END, f" - {file}\n")
            messagebox.showwarning("Scan Complete", "Virus detected! Please check the infected files list.")
        else:
            self.result_text.insert(tk.END, "✅ No infected files found.\n")
            messagebox.showinfo("Scan Complete", "Your system is clean.")
        self.result_text.config(state='disabled')

    def update_progress(self, value):
        self.progress["value"] = value
        self.root.update_idletasks()


# --------- Main Function ---------
def main():
    root = tk.Tk()
    app = AntivirusGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()