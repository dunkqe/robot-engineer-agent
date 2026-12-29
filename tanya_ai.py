from ollama import chat

pesan = [
    {"role": "system", "content": "Robot ini memiliki arus normal 180 mA. ketika beban berlebih maka arusnya akan bertambah besar dari 180 mA. rumusnya adalah arus = (tegangan baterai - tegangan lawan) / hambatan motor. Begitupun ketika motor macet total maka akan menghasilkan arus tertinggi dikarenakan tegangan lawannya adalah 0 V. Tugas anda adalah untuk mendeteksi penyebab keanehan pada robot saya dan memberikan step by step penyelesaian masalah memakai jenis tes yang sudah saya program lewat phyton."},
    {"role": "user", "content": "Motor diam dan arusnya hanya 2 mA. Apa penyebabnya? Jawab singkat."},
]

jawaban = chat(model = "qwen3.5:4b", messages = pesan, think = False)
print(jawaban.message.content)