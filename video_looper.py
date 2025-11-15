#!/usr/bin/env python3
"""
Video Looper Tool
Tool untuk melakukan looping video pendek menjadi lebih panjang
"""

import argparse
import os
import sys
from pathlib import Path


def check_ffmpeg():
    """Check if ffmpeg is installed"""
    import subprocess
    try:
        subprocess.run(['ffmpeg', '-version'], 
                      stdout=subprocess.DEVNULL, 
                      stderr=subprocess.DEVNULL, 
                      check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def loop_video(input_file, output_file, loop_count):
    """
    Loop video menggunakan ffmpeg
    
    Args:
        input_file: Path ke file video input
        output_file: Path ke file video output
        loop_count: Jumlah loop yang diinginkan
    """
    import subprocess
    
    if not os.path.exists(input_file):
        print(f"❌ Error: File '{input_file}' tidak ditemukan!")
        return False
    
    if loop_count < 1:
        print("❌ Error: Jumlah loop harus minimal 1!")
        return False
    
    print(f"🎬 Memproses video...")
    print(f"📁 Input: {input_file}")
    print(f"🔄 Jumlah loop: {loop_count}")
    print(f"💾 Output: {output_file}")
    print()
    
    # Buat file list untuk concat
    list_file = "filelist.txt"
    try:
        with open(list_file, 'w') as f:
            for _ in range(loop_count):
                # Gunakan path absolute untuk menghindari masalah
                abs_path = os.path.abspath(input_file)
                f.write(f"file '{abs_path}'\n")
        
        # Jalankan ffmpeg untuk concat video
        cmd = [
            'ffmpeg',
            '-f', 'concat',
            '-safe', '0',
            '-i', list_file,
            '-c', 'copy',
            '-y',  # Overwrite output file jika ada
            output_file
        ]
        
        print("⏳ Sedang memproses... (ini mungkin memakan waktu)")
        result = subprocess.run(cmd, 
                              capture_output=True, 
                              text=True)
        
        if result.returncode == 0:
            print(f"✅ Berhasil! Video telah di-loop {loop_count}x")
            print(f"📦 File output: {output_file}")
            
            # Tampilkan ukuran file
            size = os.path.getsize(output_file) / (1024 * 1024)  # MB
            print(f"📊 Ukuran file: {size:.2f} MB")
            return True
        else:
            print("❌ Error saat memproses video!")
            print(f"Error: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False
    finally:
        # Hapus file temporary
        if os.path.exists(list_file):
            os.remove(list_file)


def main():
    parser = argparse.ArgumentParser(
        description='🎬 Video Looper - Tool untuk melakukan looping video',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh penggunaan:
  python video_looper.py input.mp4 -l 5
  python video_looper.py input.mp4 -l 10 -o output_looped.mp4
  python video_looper.py video.mov -l 3 -o result.mp4
        """
    )
    
    parser.add_argument('input', 
                       help='File video input yang akan di-loop')
    parser.add_argument('-l', '--loop', 
                       type=int, 
                       required=True,
                       help='Jumlah loop yang diinginkan (contoh: 5)')
    parser.add_argument('-o', '--output', 
                       help='Nama file output (default: input_looped.mp4)')
    
    args = parser.parse_args()
    
    # Check ffmpeg
    if not check_ffmpeg():
        print("❌ Error: ffmpeg tidak ditemukan!")
        print("📦 Silakan install ffmpeg terlebih dahulu:")
        print("   - Ubuntu/Debian: sudo apt-get install ffmpeg")
        print("   - Amazon Linux: sudo dnf install ffmpeg")
        print("   - macOS: brew install ffmpeg")
        sys.exit(1)
    
    # Tentukan output filename
    if args.output:
        output_file = args.output
    else:
        input_path = Path(args.input)
        output_file = f"{input_path.stem}_looped{input_path.suffix}"
    
    # Proses video
    success = loop_video(args.input, output_file, args.loop)
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
