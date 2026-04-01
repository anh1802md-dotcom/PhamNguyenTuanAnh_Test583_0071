import tkinter as tk
from tkinter import ttk, messagebox

class TranspositionCipher:
    def __init__(self, key):
        self.key = key
    
    def encrypt(self, plaintext):
        key_order = [int(k) - 1 for k in self.key]
        key_len = len(key_order)
        
        # Padding nếu cần
        if len(plaintext) % key_len != 0:
            plaintext += 'X' * (key_len - len(plaintext) % key_len)
        
        # Tạo ma trận
        matrix = [list(plaintext[i:i+key_len]) for i in range(0, len(plaintext), key_len)]
        
        # Hoán vị theo key
        ciphertext = ''
        for row in matrix:
            for col_idx in key_order:
                ciphertext += row[col_idx]
        
        return ciphertext
    
    def decrypt(self, ciphertext):
        key_order = [int(k) - 1 for k in self.key]
        key_len = len(key_order)
        
        # Tạo key nghịch đảo
        inverse_key = [0] * key_len
        for i, k in enumerate(key_order):
            inverse_key[k] = i
        
        # Tạo ma trận
        matrix = [list(ciphertext[i:i+key_len]) for i in range(0, len(ciphertext), key_len)]
        
        # Hoàn vị ngược theo key
        plaintext = ''
        for row in matrix:
            for col_idx in inverse_key:
                plaintext += row[col_idx]
        
        return plaintext.rstrip('X')

class TranspositionUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Transposition Cipher Tool")
        self.root.geometry("600x500")
        
        # Tiêu đề
        title_label = tk.Label(root, text="🔐 Transposition Cipher", 
                              font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Frame input
        input_frame = tk.Frame(root)
        input_frame.pack(pady=10, padx=20, fill=tk.X)
        
        # Text input
        tk.Label(input_frame, text="Plaintext/Ciphertext:", 
                font=("Arial", 10, "bold")).grid(row=0, column=0, sticky='w')
        self.text_input = tk.Text(input_frame, height=5, width=50)
        self.text_input.grid(row=1, column=0, pady=5, padx=5)
        
        # Key input
        tk.Label(input_frame, text="Transposition Key:", 
                font=("Arial", 10, "bold")).grid(row=0, column=1, sticky='w')
        self.key_input = tk.Entry(input_frame, width=20)
        self.key_input.grid(row=1, column=1, pady=5, padx=5)
        self.key_input.insert(0, "4312")
        
        # Buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)
        
        self.encrypt_btn = tk.Button(button_frame, text="🔐 Encrypt", 
                                    command=self.encrypt_text, 
                                    bg="#4CAF50", fg="white", 
                                    width=15, height=2)
        self.encrypt_btn.grid(row=0, column=0, padx=10)
        
        self.decrypt_btn = tk.Button(button_frame, text="🔓 Decrypt", 
                                    command=self.decrypt_text, 
                                    bg="#2196F3", fg="white", 
                                    width=15, height=2)
        self.decrypt_btn.grid(row=0, column=1, padx=10)
        
        # Result
        result_frame = tk.Frame(root)
        result_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(result_frame, text="Result:", 
                font=("Arial", 10, "bold")).pack(anchor='w')
        self.result_output = tk.Text(result_frame, height=5, width=50)
        self.result_output.pack(pady=5)
        
        # Clear button
        clear_btn = tk.Button(root, text="🗑️ Clear", 
                             command=self.clear_all, 
                             bg="#f44336", fg="white", 
                             width=15, height=2)
        clear_btn.pack(pady=10)
    
    def encrypt_text(self):
        text = self.text_input.get("1.0", tk.END).strip()
        key = self.key_input.get().strip()
        
        if not text or not key:
            messagebox.showerror("Error", "Vui lòng nhập đầy đủ text và key!")
            return
        
        if not key.isdigit():
            messagebox.showerror("Error", "Key phải là số!")
            return
        
        try:
            cipher = TranspositionCipher(key)
            result = cipher.encrypt(text.upper().replace(" ", ""))
            self.result_output.delete("1.0", tk.END)
            self.result_output.insert("1.0", result)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def decrypt_text(self):
        text = self.text_input.get("1.0", tk.END).strip()
        key = self.key_input.get().strip()
        
        if not text or not key:
            messagebox.showerror("Error", "Vui lòng nhập đầy đủ text và key!")
            return
        
        if not key.isdigit():
            messagebox.showerror("Error", "Key phải là số!")
            return
        
        try:
            cipher = TranspositionCipher(key)
            result = cipher.decrypt(text.upper().replace(" ", ""))
            self.result_output.delete("1.0", tk.END)
            self.result_output.insert("1.0", result)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def clear_all(self):
        self.text_input.delete("1.0", tk.END)
        self.key_input.delete(0, tk.END)
        self.key_input.insert(0, "4312")
        self.result_output.delete("1.0", tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = TranspositionUI(root)
    root.mainloop()