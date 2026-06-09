import os
import sys
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

# Setup Console
console = Console()

# 1. Konfigurasi Bank Soal
BANK_SOAL = [
    {"soal": "Ubah 'Kataba' (Dia laki-laki menulis) ke bentuk SAYA ('Saya telah menulis')!", "kunci": "katabtu"},
    {"soal": "Ubah Fi'il Madhi 'Akala' menjadi Fi'il Amr untuk KAMU LAKI-LAKI!", "kunci": "kul"},
    {"soal": "Ubah 'Huwa Yadzhabu' menjadi bentuk KITA (Nahnu)!", "kunci": "nadzhabu"},
    {"soal": "Bentuk Fi'il Mudhari' dari 'Qara'a' untuk DIA PEREMPUAN (Hiya)?", "kunci": "taqra'u"},
    {"soal": "Ubah 'Jalasa' menjadi Fi'il Amr untuk SEORANG PEREMPUAN!", "kunci": "ijlisi"},
    {"soal": "Bagaimana cara mengatakan 'Kalian laki-laki (Antum) telah belajar' dari kata 'Darasna'?", "kunci": "darastum"},
    {"soal": "Ubah 'Yasrabu' menjadi bentuk LARANGAN untuk laki-laki!", "kunci": "la tasyrab"},
    {"soal": "Ubah Fi'il Madhi 'Fataha' untuk pelaku KAMU PEREMPUAN (Anti)?", "kunci": "fatahti"},
    {"soal": "Ubah Fi'il Mudhari' 'Yusafiru' untuk subjek KAMU LAKI-LAKI (Anta)!", "kunci": "tusafiru"},
    {"soal": "Bagaimana 'Mereka berdua laki-laki (Huma) sedang masuk' dari 'Dakhala'?", "kunci": "yadkhulani"},
    {"soal": "Ubah 'Sami'a' menjadi Isim Fa'il bentuk tunggal laki-laki!", "kunci": "saami"},
    {"soal": "Bentuk jamak dari 'Muslimun' untuk perempuan?", "kunci": "muslimat"},
    {"soal": "Ubah 'Ghasala' menjadi Isim Maf'ul!", "kunci": "maghsul"},
    {"soal": "Ubah Fi'il Mudhari' 'Yatakallamu' untuk SAYA (Ana)?", "kunci": "atakallamu"},
    {"soal": "Ubah perintah 'I'mal' untuk KALIAN PEREMPUAN (Antunna)!", "kunci": "i'malna"},
    {"soal": "Bentuk Fi'il Madhi dari 'Yajlisu'?", "kunci": "jalasa"},
    {"soal": "Ubah 'Anta tusa'idu abaka' untuk subjek MEREKA LAKI-LAKI (Hum)!", "kunci": "yusa'iduna"},
    {"soal": "Apa bentuk Isim Makan dari 'Sajada'?", "kunci": "masjid"},
    {"soal": "Ubah 'Kharija' menjadi Fi'il Amr untuk KALIAN LAKI-LAKI (Antum)!", "kunci": "ukhruju"},
    {"soal": "Bagaimana cara mengatakan 'Kalian berdua (Antuma) telah pulang' dari 'Raja'a'?", "kunci": "raja'tuma"}
]

def main():
    console.print(Panel.fit("[bold green]🌟 ARABIC DRILLING (MODE OFFLINE/STABIL) 🌟[/bold green]"))
    score = 0
    
    for index, item in enumerate(BANK_SOAL):
        console.print(f"\n[bold cyan]📋 SOAL NO. {index+1}[/bold cyan]")
        console.print(f"[bold white]{item['soal']}[/bold white]")
        
        user_answer = Prompt.ask("[bold magenta]Jawaban Anda[/bold magenta]")
        
        # Logika penilaian instan (tidak tergantung koneksi API)
        if item['kunci'].lower() in user_answer.lower():
            score += 5
            console.print("[green]✅ Mumtaz! Jawaban benar.[/green]")
        else:
            console.print(f"[red]❌ Kurang tepat. Kunci: {item['kunci']}[/red]")
            
    console.print(f"\n[bold gold1]🎉 Skor Akhir Anda: {score} / 100 🎉[/bold gold1]")
    input("\nTekan Enter untuk selesai...")

if __name__ == "__main__":
    main()