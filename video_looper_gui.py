#!/usr/bin/env python3
"""
Video Looper Tool - GUI Version
Tool GUI untuk melakukan looping video pendek menjadi lebih panjang
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import sys
import subprocess
import threading
from pathlib import Path


class VideoLooperGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎬 Video Looper Tool")
        self.root.geometry("700x550")
        self.root.resizable(False, False)
        
        # Variables
        self.input_file = tk.StringVar()
        self.output_file = tk.StringVar()
        self.loop_count = tk.IntVar(value=5)
        self.is_processing = False
        
        # Setup UI
        self.setup_ui()
        
        # Check ffmpeg on startup
        self.root.after(100, self.check_ffmpeg_installation)
    
    def setup_ui(self):
        """Setup user interface"""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="🎬 Video Looper Tool", 
            font=("Arial", 20, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 10))
        
        subtitle_label = ttk.Label(
            main_frame, 
            text="Loop video pendek menjadi lebih panjang", 
            font=("Arial", 10)
        )
        subtitle_label.grid(row=1, column=0, columnspan=3, pady=(0, 20))
        
        # Input file section
        input_frame = ttk.LabelFrame(main_frame, text="📁 File Video Input", padding="10")
        input_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Entry(
            input_frame, 
            textvariable=self.input_file, 
            width=60,
            state="readonly"
        ).grid(row=0, column=0, padx=(0, 10))
        
        ttk.Button(
            input_frame, 
            text="Browse...", 
            command=self.browse_input_file
        ).grid(row=0, column=1)
        
        # Loop count section
        loop_frame = ttk.LabelFrame(main_frame, text="🔄 Jumlah Loop", padding="10")
        loop_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Label(loop_frame, text="Berapa kali video akan di-loop:").grid(row=0, column=0, sticky=tk.W)
        
        loop_spinbox = ttk.Spinbox(
            loop_frame,
            from_=1,
            to=100,
            textvariable=self.loop_count,
            width=10,
            font=("Arial", 12)
        )
        loop_spinbox.grid(row=0, column=1, padx=(10, 0))
        
        ttk.Label(loop_frame, text="kali").grid(row=0, column=2, padx=(5, 0))
        
        # Output file section
        output_frame = ttk.LabelFrame(main_frame, text="💾 File Output", padding="10")
        output_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Entry(
            output_frame, 
            textvariable=self.output_file, 
            width=60
        ).grid(row=0, column=0, padx=(0, 10))
        
        ttk.Button(
            output_frame, 
            text="Browse...", 
            command=self.browse_output_file
        ).grid(row=0, column=1)
        
        ttk.Label(
            output_frame, 
            text="(Kosongkan untuk auto-generate nama file)",
            font=("Arial", 8),
            foreground="gray"
        ).grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(5, 0))
        
        # Progress section
        progress_frame = ttk.LabelFrame(main_frame, text="📊 Progress", padding="10")
        progress_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 15))
        
        self.progress_bar = ttk.Progressbar(
            progress_frame, 
            mode='indeterminate',
            length=600
        )
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        self.status_label = ttk.Label(
            progress_frame, 
            text="Siap untuk memproses video",
            font=("Arial", 9)
        )
        self.status_label.grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=3, pady=(10, 0))
        
        self.process_button = ttk.Button(
            button_frame,
            text="🚀 Proses Video",
            command=self.process_video,
            width=20
        )
        self.process_button.grid(row=0, column=0, padx=5)
        
        ttk.Button(
            button_frame,
            text="❌ Keluar",
            command=self.root.quit,
            width=20
        ).grid(row=0, column=1, padx=5)
        
        # Info footer
        info_label = ttk.Label(
            main_frame,
            text="💡 Tip: Pastikan ffmpeg sudah terinstall di sistem Anda",
            font=("Arial", 8),
            foreground="blue"
        )
        info_label.grid(row=7, column=0, columnspan=3, pady=(20, 0))
    
    def check_ffmpeg_installation(self):
        """Check if ffmpeg is installed"""
        try:
            subprocess.run(
                ['ffmpeg', '-version'],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=True
            )
            self.update_status("✅ ffmpeg terdeteksi - Siap untuk memproses video")
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.update_status("⚠️ ffmpeg tidak terdeteksi - Install ffmpeg terlebih dahulu!")
            messagebox.showwarning(
                "ffmpeg Tidak Ditemukan",
                "ffmpeg tidak terdeteksi di sistem Anda!\n\n"
                "Silakan install ffmpeg terlebih dahulu:\n"
                "- Ubuntu/Debian: sudo apt-get install ffmpeg\n"
                "- Amazon Linux: sudo dnf install ffmpeg\n"
                "- macOS: brew install ffmpeg\n"
                "- Windows: Download dari ffmpeg.org"
            )
    
    def browse_input_file(self):
        """Open file dialog to select input video"""
        filename = filedialog.askopenfilename(
            title="Pilih File Video Input",
            filetypes=[
                ("Video files", "*.mp4 *.mov *.avi *.mkv *.flv *.wmv *.webm"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.input_file.set(filename)
            # Auto-generate output filename
            if not self.output_file.get():
                input_path = Path(filename)
                output_name = f"{input_path.stem}_looped{input_path.suffix}"
                output_path = input_path.parent / output_name
                self.output_file.set(str(output_path))
    
    def browse_output_file(self):
        """Open file dialog to select output location"""
        filename = filedialog.asksaveasfilename(
            title="Simpan File Output Sebagai",
            defaultextension=".mp4",
            filetypes=[
                ("MP4 files", "*.mp4"),
                ("MOV files", "*.mov"),
                ("AVI files", "*.avi"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.output_file.set(filename)
    
    def update_status(self, message):
        """Update status label"""
        self.status_label.config(text=message)
        self.root.update_idletasks()
    
    def validate_inputs(self):
        """Validate user inputs"""
        if not self.input_file.get():
            messagebox.showerror("Error", "Silakan pilih file video input!")
            return False
        
        if not os.path.exists(self.input_file.get()):
            messagebox.showerror("Error", "File input tidak ditemukan!")
            return False
        
        if self.loop_count.get() < 1:
            messagebox.showerror("Error", "Jumlah loop harus minimal 1!")
            return False
        
        # Generate output filename if not specified
        if not self.output_file.get():
            input_path = Path(self.input_file.get())
            output_name = f"{input_path.stem}_looped{input_path.suffix}"
            output_path = input_path.parent / output_name
            self.output_file.set(str(output_path))
        
        return True
    
    def process_video(self):
        """Process video in a separate thread"""
        if self.is_processing:
            messagebox.showwarning("Peringatan", "Sedang memproses video, mohon tunggu...")
            return
        
        if not self.validate_inputs():
            return
        
        # Confirm with user
        confirm = messagebox.askyesno(
            "Konfirmasi",
            f"Proses video dengan pengaturan berikut?\n\n"
            f"Input: {os.path.basename(self.input_file.get())}\n"
            f"Loop: {self.loop_count.get()}x\n"
            f"Output: {os.path.basename(self.output_file.get())}"
        )
        
        if not confirm:
            return
        
        # Start processing in thread
        self.is_processing = True
        self.process_button.config(state="disabled")
        self.progress_bar.start(10)
        
        thread = threading.Thread(target=self.loop_video_thread, daemon=True)
        thread.start()
    
    def loop_video_thread(self):
        """Thread function to loop video"""
        try:
            input_file = self.input_file.get()
            output_file = self.output_file.get()
            loop_count = self.loop_count.get()
            
            self.update_status(f"🎬 Memproses video... (Loop: {loop_count}x)")
            
            # Create filelist for concat
            list_file = "filelist_gui.txt"
            abs_input = os.path.abspath(input_file)
            
            with open(list_file, 'w') as f:
                for _ in range(loop_count):
                    f.write(f"file '{abs_input}'\n")
            
            # Run ffmpeg
            cmd = [
                'ffmpeg',
                '-f', 'concat',
                '-safe', '0',
                '-i', list_file,
                '-c', 'copy',
                '-y',
                output_file
            ]
            
            self.update_status("⏳ Sedang memproses... (ini mungkin memakan waktu)")
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True
            )
            
            # Cleanup
            if os.path.exists(list_file):
                os.remove(list_file)
            
            # Check result
            if result.returncode == 0:
                size = os.path.getsize(output_file) / (1024 * 1024)
                self.update_status(f"✅ Berhasil! File: {os.path.basename(output_file)} ({size:.2f} MB)")
                
                messagebox.showinfo(
                    "Berhasil!",
                    f"Video berhasil di-loop {loop_count}x!\n\n"
                    f"File output: {output_file}\n"
                    f"Ukuran: {size:.2f} MB"
                )
            else:
                self.update_status("❌ Error saat memproses video!")
                messagebox.showerror(
                    "Error",
                    f"Gagal memproses video!\n\n{result.stderr[:500]}"
                )
        
        except Exception as e:
            self.update_status(f"❌ Error: {str(e)}")
            messagebox.showerror("Error", f"Terjadi kesalahan:\n{str(e)}")
        
        finally:
            self.is_processing = False
            self.progress_bar.stop()
            self.process_button.config(state="normal")


def main():
    """Main function"""
    root = tk.Tk()
    app = VideoLooperGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
