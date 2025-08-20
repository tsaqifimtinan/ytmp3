import tkinter as tk
from tkinter import messagebox, filedialog
import threading
from mp3converter import YouTubeSoundCloudToMP3Converter, check_dependencies

class MP3ConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube, YouTube Music & SoundCloud to MP3 Converter")
        self.root.geometry("500x250")
        self.root.resizable(False, False)

        self.output_dir = None
        self.converter = None

        self.create_widgets()
        self.check_deps_and_init()

    def create_widgets(self):
        tk.Label(self.root, text="Enter YouTube, YouTube Music, or SoundCloud URL:", font=("Arial", 12)).pack(pady=10)
        self.url_entry = tk.Entry(self.root, width=60, font=("Arial", 11))
        self.url_entry.pack(pady=5)

        self.dir_btn = tk.Button(self.root, text="Choose Output Folder", command=self.choose_dir)
        self.dir_btn.pack(pady=5)

        self.convert_btn = tk.Button(self.root, text="Convert to MP3", command=self.convert)
        self.convert_btn.pack(pady=10)

        self.status_label = tk.Label(self.root, text="", font=("Arial", 10), fg="blue")
        self.status_label.pack(pady=5)

    def check_deps_and_init(self):
        self.status_label.config(text="Checking dependencies...")
        if not check_dependencies():
            messagebox.showerror("Missing Dependencies", "Please install missing dependencies and try again.")
            self.root.destroy()
        else:
            self.converter = YouTubeSoundCloudToMP3Converter()
            self.status_label.config(text="Ready.")

    def choose_dir(self):
        dir_path = filedialog.askdirectory()
        if dir_path:
            self.output_dir = dir_path
            self.converter = YouTubeSoundCloudToMP3Converter(output_dir=dir_path)
            self.status_label.config(text=f"Output folder set: {dir_path}")

    def convert(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("Input Error", "Please enter a valid URL.")
            return
        # Always create a new converter instance for each conversion
        output_dir = self.output_dir if self.output_dir else None
        converter = YouTubeSoundCloudToMP3Converter(output_dir=output_dir)
        if not converter.is_valid_url(url):
            messagebox.showerror("Invalid URL", "Invalid YouTube, YouTube Music, or SoundCloud URL.")
            return
        
        # Disable the convert button to prevent multiple conversions
        self.convert_btn.config(state='disabled')
        self.status_label.config(text="Processing...")
        self.root.update()
        
        # Run the conversion in a separate thread
        threading.Thread(target=self._run_conversion, args=(converter, url), daemon=True).start()

    def _run_conversion(self, converter, url):
        """Run the conversion in a separate thread to keep GUI responsive"""
        try:
            success = converter.download_and_convert(url)
            # Use root.after to update GUI from main thread
            if success:
                self.root.after(0, lambda: self._conversion_success())
            else:
                self.root.after(0, lambda: self._conversion_failed())
        except Exception as e:
            self.root.after(0, lambda: self._conversion_error(str(e)))

    def _conversion_success(self):
        """Handle successful conversion (runs on main thread)"""
        messagebox.showinfo("Success", "Conversion completed successfully!")
        self.status_label.config(text="Done!")
        self.convert_btn.config(state='normal')

    def _conversion_failed(self):
        """Handle failed conversion (runs on main thread)"""
        messagebox.showerror("Failed", "Conversion failed. Please try again.")
        self.status_label.config(text="Failed.")
        self.convert_btn.config(state='normal')

    def _conversion_error(self, error_msg):
        """Handle conversion error (runs on main thread)"""
        messagebox.showerror("Error", f"Unexpected error: {error_msg}")
        self.status_label.config(text="Error.")
        self.convert_btn.config(state='normal')

if __name__ == "__main__":
    root = tk.Tk()
    app = MP3ConverterApp(root)
    root.mainloop()
